"""Load versioned rule files and apply explicitly approved overrides."""

import json
from hashlib import sha256
from pathlib import Path
from typing import Any, Optional

from pydantic import BaseModel, Field, ValidationError


class EvaluationRules(BaseModel):
    version: str
    threshold: float = Field(ge=0, le=100)
    weights: dict[str, float]
    judge_scores_are_estimates: bool = True
    hard_failures: list[str]


class RetryRules(BaseModel):
    version: str
    max_retries: int = Field(ge=0, le=2)
    retry_on_hard_failure: bool = True
    retrieve_again_on_retry: bool = True
    never_label_failed_answer_verified: bool = True


class RuleBundle(BaseModel):
    version: str
    evaluation: EvaluationRules
    retry: RetryRules
    financial: dict[str, Any]
    answers: dict[str, Any]
    citations: dict[str, Any]
    risk: dict[str, Any]
    prices: dict[str, Any]


REQUIRED_WEIGHTS = {
    "groundedness",
    "numerical_accuracy",
    "citation_validity",
    "answer_relevance",
    "completeness",
}

ALLOWED_OVERRIDES = {
    "evaluation.json": {"threshold": ("number", 0, 100)},
    "retry_policy.json": {"max_retries": (int, 0, 2)},
}


def rules_dir(explicit: Optional[str] = None) -> Path:
    if explicit:
        path = Path(explicit)
        if path.is_absolute():
            return path
        backend_root = Path(__file__).resolve().parents[2]
        candidate = backend_root / path
        if candidate.exists():
            return candidate
        return Path.cwd() / path
    return Path(__file__).resolve().parents[2] / "rules"


def _read(path: Path) -> dict[str, Any]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or "version" not in data:
        raise ValueError(f"{path.name} must be a JSON object with a version")
    return data


def validate_override(rule_file: str, changes: dict[str, Any]) -> dict[str, Any]:
    """Reject free-text or unknown fields. Only allowlisted values can be approved."""
    spec = ALLOWED_OVERRIDES.get(rule_file)
    if spec is None:
        raise ValueError(f"{rule_file} cannot be changed through feedback")
    if not changes or set(changes) - set(spec):
        raise ValueError("Proposal contains fields that are not allowlisted")
    cleaned: dict[str, Any] = {}
    for key, value in changes.items():
        kind, low, high = spec[key]
        if kind == "number":
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{key} has the wrong type")
        else:
            if kind is int and isinstance(value, bool):
                raise ValueError(f"{key} must be an integer")
            if not isinstance(value, kind):
                raise ValueError(f"{key} has the wrong type")
        if not (low <= value <= high):
            raise ValueError(f"{key} is outside {low}..{high}")
        cleaned[key] = value
    return cleaned


def load_rules(directory: Optional[str] = None, overrides: Optional[dict[str, dict[str, Any]]] = None) -> RuleBundle:
    folder = rules_dir(directory)
    evaluation = _read(folder / "evaluation.json")
    retry = _read(folder / "retry_policy.json")
    financial = _read(folder / "financial_calculations.json")
    answers = _read(folder / "answer_generation.json")
    citations = _read(folder / "citations.json")
    risk = _read(folder / "risk_analysis.json")
    prices = _read(folder / "model_prices.json")

    for rule_file, fields in overrides or {}.items():
        validate_override(rule_file, fields)
        if rule_file == "evaluation.json":
            evaluation.update(fields)
        elif rule_file == "retry_policy.json":
            retry.update(fields)

    if set(evaluation.get("weights", {})) != REQUIRED_WEIGHTS:
        raise ValueError("Evaluation weights must include the five configured metrics")
    if abs(sum(evaluation["weights"].values()) - 100) > 0.01:
        raise ValueError("Evaluation weights must sum to 100 before normalization of N/A metrics")

    try:
        bundle = RuleBundle(
            version="",
            evaluation=EvaluationRules.model_validate(evaluation),
            retry=RetryRules.model_validate(retry),
            financial=financial,
            answers=answers,
            citations=citations,
            risk=risk,
            prices=prices,
        )
    except ValidationError as exc:
        raise ValueError(f"Rule validation failed: {exc}") from exc

    fingerprint = sha256(
        json.dumps(
            {
                "evaluation": evaluation,
                "retry": retry,
                "financial": financial["version"],
                "answers": answers["version"],
                "citations": citations["version"],
                "risk": risk["version"],
                "prices": prices["version"],
            },
            sort_keys=True,
        ).encode()
    ).hexdigest()[:12]
    bundle.version = fingerprint
    return bundle
