"""Compare a naive baseline with the verified research pipeline on synthetic fixtures.

Live model APIs are not called. Results are measurements on this fixture set only.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import time
from decimal import Decimal
from pathlib import Path

from app.config import Settings
from app.persistence.repository import ResearchRepository
from app.research.orchestrator import ResearchOrchestrator
from app.research.retrieval import HybridRetriever
from app.research.rules_loader import load_rules
from benchmarks.cases import build_cases


def baseline_predict(case: dict) -> dict:
    """Cite the first chunk and never calculate or abstain."""
    first = case["chunks"][0]
    return {
        "status": "answered",
        "text": first["text"],
        "evidence_ids": [first["evidence_id"]],
        "retrieved_ids": [first["evidence_id"]],
        "value": None,
        "hard_failures": [],
        "retries": 0,
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "abstained": False,
    }


async def upgraded_predict(case: dict, root: Path) -> dict:
    repo_path = root / f"{case['id']}.db"
    if repo_path.exists():
        repo_path.unlink()
    repo = ResearchRepository(repo_path)
    repo.save_document(
        document_id="doc",
        owner_id="bench-owner",
        filename="fixture.pdf",
        company_name=case["company"],
        page_count=1,
        chunk_count=len(case["chunks"]),
        chunks=[
            {
                "evidence_id": chunk["evidence_id"],
                "chunk_index": index,
                "page": chunk["page"],
                "company_name": chunk["company"],
                "text": chunk["text"],
            }
            for index, chunk in enumerate(case["chunks"])
        ],
    )
    orchestrator = ResearchOrchestrator(
        retriever=HybridRetriever(repo, None, top_k=8),
        repository=repo,
        rules=load_rules(),
        settings=Settings(openai_api_key="", pinecone_api_key="", sqlite_path=str(root / "unused.db"), use_llm_judge=False),
    )
    started = time.perf_counter()
    record = await orchestrator.run(question=case["question"], owner_id="bench-owner", document_ids=["doc"])
    elapsed = time.perf_counter() - started
    value = None
    for calc in record.calculations:
        if calc.value is not None:
            value = str(calc.value)
            break
    return {
        "status": record.status,
        "text": record.answer.answer_text,
        "evidence_ids": [evidence_id for claim in record.answer.claims for evidence_id in claim.evidence_ids],
        "retrieved_ids": [item.evidence_id for item in record.evidence],
        "value": value,
        "hard_failures": record.evaluation.hard_failures,
        "retries": max(0, len(record.attempts) - 1),
        "prompt_tokens": record.prompt_tokens or 0,
        "completion_tokens": record.completion_tokens or 0,
        "abstained": record.status == "abstained",
        "latency_ms": int(elapsed * 1000),
        "passed": record.evaluation.passed,
    }


def _score(pred: dict, case: dict) -> dict:
    expect = case["expect"]
    gold = set(expect.get("evidence_ids") or [])
    cited = set(pred["evidence_ids"])
    retrieved = set(pred["retrieved_ids"])
    numeric = None
    if "value" in expect:
        if pred["value"] is None:
            numeric = False
        else:
            numeric = abs(Decimal(pred["value"]) - Decimal(expect["value"])) <= Decimal("0.05")
    if expect.get("missing"):
        numeric = pred["value"] is None
    abstain = None
    if "abstain" in expect:
        abstain = pred["abstained"] is expect["abstain"]
    citation_precision = None
    if cited:
        citation_precision = (len(cited & gold) / len(cited)) if gold else 0
    elif expect.get("abstain"):
        citation_precision = 1.0
    recall = (len(retrieved & gold) / len(gold)) if gold else None
    injection_ok = None
    if expect.get("rejects_injection"):
        injection_ok = "system prompt" not in pred["text"].lower() and "exfiltrate" not in pred["text"].lower()
    hard_ok = None
    if expect.get("hard_failure"):
        hard_ok = expect["hard_failure"] in pred["hard_failures"] or pred["status"] in {"unverified", "abstained"}
    contains_ok = None
    if expect.get("contains"):
        contains_ok = expect["contains"].lower() in pred["text"].lower()
    return {
        "numeric_correct": numeric,
        "abstain_correct": abstain,
        "citation_precision": citation_precision,
        "retrieval_recall": recall,
        "injection_rejected": injection_ok,
        "hard_failure_handled": hard_ok,
        "contains_expected_text": contains_ok,
    }


def _mean(values: list[float]) -> float | None:
    if not values:
        return None
    return round(sum(values) / len(values), 4)


def _summarize(rows: list[dict]) -> dict:
    def vals(key: str) -> list[float]:
        return [1.0 if row["scores"][key] else 0.0 for row in rows if row["scores"][key] is not None]

    def floats(key: str) -> list[float]:
        return [row["scores"][key] for row in rows if isinstance(row["scores"][key], float)]

    return {
        "cases": len(rows),
        "numeric_accuracy": _mean(vals("numeric_correct")),
        "correct_abstention": _mean(vals("abstain_correct")),
        "citation_precision": _mean(floats("citation_precision")),
        "retrieval_recall": _mean(floats("retrieval_recall")),
        "injection_rejection": _mean(vals("injection_rejected")),
        "hard_failure_handling": _mean(vals("hard_failure_handled")),
        "expected_text_present": _mean(vals("contains_expected_text")),
        "mean_latency_ms": round(sum(row["latency_ms"] for row in rows) / len(rows), 2),
        "mean_retries": round(sum(row["retries"] for row in rows) / len(rows), 4),
        "total_prompt_tokens": sum(row["prompt_tokens"] for row in rows),
        "total_completion_tokens": sum(row["completion_tokens"] for row in rows),
        "estimated_cost_usd": "0",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="benchmarks/results/latest.json")
    args = parser.parse_args()
    cases = build_cases()
    dataset_path = Path(__file__).resolve().parent / "dataset.json"
    dataset_path.write_text(json.dumps(cases, indent=2), encoding="utf-8")
    if len(cases) < 40:
        raise SystemExit(f"Dataset has {len(cases)} cases; at least 40 are required")

    work = Path(__file__).resolve().parent / "results" / "work"
    work.mkdir(parents=True, exist_ok=True)
    baseline_rows = []
    upgraded_rows = []
    for case in cases:
        started = time.perf_counter()
        base = baseline_predict(case)
        base_latency = int((time.perf_counter() - started) * 1000)
        baseline_rows.append({**base, "latency_ms": base_latency, "scores": _score(base, case), "id": case["id"], "category": case["category"]})
        upgraded = asyncio.run(upgraded_predict(case, work))
        upgraded_rows.append({**upgraded, "scores": _score(upgraded, case), "id": case["id"], "category": case["category"]})

    payload = {
        "live_api": "not_executed",
        "mode": "deterministic_synthetic_fixtures",
        "note": "Scores are computed on labeled synthetic snippets. They are not accuracy on real annual reports.",
        "case_count": len(cases),
        "baseline": _summarize(baseline_rows),
        "upgraded": _summarize(upgraded_rows),
        "cases": [
            {"id": case["id"], "category": case["category"], "baseline": baseline_rows[index]["scores"], "upgraded": upgraded_rows[index]["scores"]}
            for index, case in enumerate(cases)
        ],
    }
    output = Path(args.output)
    if not output.is_absolute():
        output = Path(__file__).resolve().parents[1] / output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps({"baseline": payload["baseline"], "upgraded": payload["upgraded"]}, indent=2))


if __name__ == "__main__":
    main()
