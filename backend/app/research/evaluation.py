"""Weighted quality gate. Inapplicable metrics are dropped and remaining weights are rescaled."""

from app.research.models import EvaluationResult, Evidence, MetricScore, ResearchAnswer, ResearchPlan
from app.research.rules_loader import RuleBundle


def _normalize(scores: dict[str, float | None], weights: dict[str, float]) -> float:
    applicable = {name: score for name, score in scores.items() if score is not None}
    total = sum(weights[name] for name in applicable)
    if total <= 0:
        return 0.0
    return sum(applicable[name] * weights[name] for name in applicable) / total


def evaluate_answer(
    *,
    question: str,
    plan: ResearchPlan,
    answer: ResearchAnswer,
    evidence: list[Evidence],
    verification: dict[str, list[str]],
    rules: RuleBundle,
    judge: dict | None = None,
    judge_error: str | None = None,
) -> EvaluationResult:
    weights = rules.evaluation.weights
    has_numbers = any(claim.kind == "derived_calculation" and claim.value is not None for claim in answer.claims)
    has_claims = bool(answer.claims)
    evidence_ids = {item.evidence_id for item in evidence}

    citation_ok = all(
        claim.evidence_ids and set(claim.evidence_ids) <= evidence_ids
        for claim in answer.claims
        if claim.kind != "uncertain"
    )
    if not has_claims:
        citation_score = 100.0
    else:
        citation_score = 100.0 if citation_ok else 0.0

    grounded = 100.0
    if verification["unsupported_claims"] or "fabricated_financial_figure" in verification["hard_failures"]:
        grounded = 0.0
    elif "unsupported_material_financial_claim" in verification["hard_failures"]:
        grounded = 0.0

    numerical = None if not plan.needs_financial and not has_numbers else (0.0 if "incorrect_deterministic_calculation" in verification["hard_failures"] else 100.0)
    if plan.needs_financial and all(claim.kind == "uncertain" for claim in answer.claims if claim.metric):
        numerical = 100.0

    question_terms = {word.lower() for word in question.split() if len(word) > 3}
    answer_terms = {word.lower().strip(".,") for word in answer.answer_text.split()}
    overlap = len(question_terms & answer_terms) / max(1, len(question_terms))
    if answer.status == "abstained" or not evidence:
        relevance = 100.0 if not has_claims else 40.0
    else:
        relevance = round(min(100.0, 40 + overlap * 60), 2)

    covered = 0
    needed = 1
    if plan.needs_financial:
        needed += 1
        if any(claim.metric for claim in answer.claims):
            covered += 1
    if plan.needs_risk:
        needed += 1
        if any(claim.claim_id.startswith("risk") for claim in answer.claims) or not any(True for _ in []):
            if any(claim.claim_id.startswith("risk") for claim in answer.claims):
                covered += 1
    if evidence or answer.status == "abstained":
        covered += 1
    completeness = round(100.0 * covered / needed, 2)

    if judge and judge_error is None:
        for name in ("groundedness", "answer_relevance", "completeness"):
            raw = judge.get(name)
            if isinstance(raw, (int, float)) and 0 <= raw <= 100:
                current = {"groundedness": grounded, "answer_relevance": relevance, "completeness": completeness}[name]
                blended = (current + float(raw)) / 2
                if name == "groundedness":
                    grounded = blended
                elif name == "answer_relevance":
                    relevance = blended
                else:
                    completeness = blended

    scores = {
        "groundedness": grounded,
        "numerical_accuracy": numerical,
        "citation_validity": citation_score,
        "answer_relevance": relevance,
        "completeness": completeness,
    }
    overall = round(_normalize(scores, weights), 2)
    hard = list(verification["hard_failures"])
    passed = overall >= rules.evaluation.threshold and not hard
    feedback_bits = []
    if hard:
        feedback_bits.append("Fix hard failures: " + ", ".join(hard) + ".")
    if "invalid_evidence_identifier" in hard:
        feedback_bits.append("Drop claims with invalid evidence and cite only retrieved ids.")
    if not feedback_bits and not passed:
        feedback_bits.append("Increase grounded support or abstain if the reports do not contain the answer.")
    if not feedback_bits:
        feedback_bits.append("Quality gate passed on the applicable metrics.")

    return EvaluationResult(
        metrics=[
            MetricScore(
                name=name,
                score=scores[name],
                applicable=scores[name] is not None,
                detail="not applicable" if scores[name] is None else "",
            )
            for name in weights
        ],
        overall_score=overall,
        threshold=rules.evaluation.threshold,
        hard_failures=hard,
        unsupported_claims=list(verification["unsupported_claims"]),
        validation_failures=list(verification["validation_failures"]),
        feedback=" ".join(feedback_bits),
        passed=passed,
        judge_used=bool(judge) and judge_error is None,
        judge_is_estimate=True,
        judge_error=judge_error,
    )
