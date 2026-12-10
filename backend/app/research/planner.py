"""Rule-based query planning. Simple questions do not spend an LLM call."""

import re

from app.research.models import ResearchPlan

_CALC = {
    "revenue_growth": ("revenue growth", "grew", "growth rate", "year-over-year", "yoy"),
    "profit_margin": ("profit margin", "operating margin", "net margin", "margin"),
    "debt_to_equity": ("debt-to-equity", "debt to equity", "d/e"),
    "roe": ("return on equity", "roe"),
}
# Extra lexical probes so both operands are retrieved. "What was ROE?" does not contain "equity".
_EXPANSIONS = {
    "revenue_growth": ("revenue",),
    "profit_margin": ("revenue", "net profit"),
    "debt_to_equity": ("debt", "equity"),
    "roe": ("net income", "equity"),
}
_RISK = ("risk", "risks", "uncertainty", "litigation", "outlook")
_COMPARE = ("compare", "comparison", "versus", " vs ", "difference between")


def _periods(question: str) -> list[str]:
    found = re.findall(r"FY\s?20\d{2}|FY\s?\d{2}|20\d{2}", question, flags=re.IGNORECASE)
    return list(dict.fromkeys(item.upper().replace(" ", "") for item in found))


def _metrics(question: str) -> list[str]:
    lowered = question.lower()
    return [name for name, phrases in _CALC.items() if any(phrase in lowered for phrase in phrases)]


def _queries(question: str, metrics: list[str]) -> list[str]:
    queries = decompose_query(question)
    for metric in metrics:
        queries.extend(_EXPANSIONS.get(metric, ()))
    return list(dict.fromkeys(item for item in queries if item))


def decompose_query(question: str) -> list[str]:
    parts = [part.strip() for part in re.split(r"\band\b|;", question, flags=re.IGNORECASE)]
    parts = [part for part in parts if len(part) > 8]
    return parts or [question.strip()]


def plan_query(question: str) -> ResearchPlan:
    text = question.strip()
    lowered = f" {text.lower()} "
    metrics = _metrics(text)
    needs_risk = any(word in lowered for word in _RISK)
    needs_comparison = any(word in lowered for word in _COMPARE)
    needs_financial = bool(metrics) or needs_comparison
    if metrics or "calculate" in lowered or "ratio" in lowered:
        task_type = "financial_calculation"
    elif needs_comparison:
        task_type = "comparison"
    elif needs_risk and not needs_financial:
        task_type = "risk_analysis"
    elif text.endswith("?") and len(text.split()) <= 14 and not needs_financial and not needs_risk:
        task_type = "factual"
    else:
        task_type = "general"

    subtasks = ["retrieve evidence"]
    if needs_financial:
        subtasks.append("calculate requested ratios from extracted figures")
    if needs_risk:
        subtasks.append("extract risk statements tied to evidence")
    if needs_comparison:
        subtasks.append("compare figures only when units and periods match")

    return ResearchPlan(
        task_type=task_type,  # type: ignore[arg-type]
        needs_retrieval=True,
        needs_financial=needs_financial,
        needs_risk=needs_risk,
        needs_comparison=needs_comparison,
        metrics=metrics,
        periods=_periods(text),
        subtasks=subtasks,
        queries=_queries(text, metrics),
        used_llm=False,
    )
