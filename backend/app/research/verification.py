"""Programmatic checks. These can force a hard failure regardless of a model judge."""

from decimal import Decimal

from app.research.finance import CALCULATORS
from app.research.financial_agent import extract_figures
from app.research.models import Calculation, Claim, Evidence, ResearchAnswer

MATERIAL = {"revenue_growth", "profit_margin", "debt_to_equity", "roe"}


def _numbers_in_text(text: str) -> list[Decimal]:
    import re

    found = []
    for raw in re.findall(r"\d+(?:\.\d+)?", text):
        found.append(Decimal(raw))
    return found


def verify(
    answer: ResearchAnswer,
    evidence: list[Evidence],
    calculations: list[Calculation],
) -> dict[str, list[str]]:
    known = {item.evidence_id: item for item in evidence}
    calc_by_metric = {calc.metric: calc for calc in calculations}
    hard: list[str] = []
    unsupported: list[str] = []
    failures: list[str] = []

    for calc in calculations:
        if calc.error == "inconsistent_period_or_unit":
            hard.append("inconsistent_period_or_unit")
            failures.append(f"{calc.metric} mixes currency, units, statements, or periods")

    for claim in answer.claims:
        if claim.kind == "uncertain":
            continue
        if any(evidence_id not in known for evidence_id in claim.evidence_ids) or not claim.evidence_ids:
            hard.append("invalid_evidence_identifier")
            failures.append(f"{claim.claim_id} cites evidence that was not retrieved")
            continue

        blob = " ".join(known[evidence_id].text for evidence_id in claim.evidence_ids)
        if claim.kind == "derived_calculation" and claim.metric in MATERIAL:
            calc = calc_by_metric.get(claim.metric or "")
            recomputed = _recompute(claim.metric or "", evidence)
            if calc is None or calc.value is None or claim.value is None:
                hard.append("unsupported_material_financial_claim")
                unsupported.append(claim.claim_id)
            elif recomputed is None or abs(claim.value - recomputed) > Decimal("0.05"):
                hard.append("incorrect_deterministic_calculation")
                failures.append(f"{claim.claim_id} does not match the recomputed ratio")
            elif calc.error:
                hard.append("inconsistent_period_or_unit")
                failures.append(calc.error)
        elif claim.kind == "verified_fact":
            if claim.value is not None and not _value_supported(claim.value, blob):
                hard.append("fabricated_financial_figure")
                unsupported.append(claim.claim_id)
            elif claim.metric in MATERIAL and claim.value is not None:
                hard.append("unsupported_material_financial_claim")
                unsupported.append(claim.claim_id)

        if claim.currency and claim.currency not in blob and claim.kind == "verified_fact":
            hard.append("inconsistent_period_or_unit")
            failures.append(f"{claim.claim_id} currency is not in the cited evidence")

    return {
        "hard_failures": list(dict.fromkeys(hard)),
        "unsupported_claims": unsupported,
        "validation_failures": failures,
    }


def _value_supported(value: Decimal, text: str) -> bool:
    for number in _numbers_in_text(text):
        if abs(number - value) <= Decimal("0.05"):
            return True
    return False


def _recompute(metric: str, evidence: list[Evidence]):
    from app.research.financial_agent import calculate

    figures = extract_figures(evidence)
    calc = calculate([metric], figures)[0]
    if calc.error or calc.value is None:
        return None
    function = CALCULATORS[metric]
    return calc.value if function else None
