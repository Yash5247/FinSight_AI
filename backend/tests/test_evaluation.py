from decimal import Decimal

from app.research.evaluation import _normalize, evaluate_answer
from app.research.models import Claim, Evidence, ResearchAnswer, ResearchPlan
from app.research.rules_loader import load_rules


def test_weights_renormalize_when_a_metric_is_not_applicable():
    weights = {"groundedness": 30, "numerical_accuracy": 25, "citation_validity": 20, "answer_relevance": 15, "completeness": 10}
    score = _normalize(
        {"groundedness": 100, "numerical_accuracy": None, "citation_validity": 100, "answer_relevance": 100, "completeness": 100},
        weights,
    )
    assert round(score, 2) == 100


def test_hard_failure_blocks_a_high_score():
    rules = load_rules()
    evidence = [Evidence(evidence_id="doc:0", document_id="doc", source="a.pdf", text="Revenue | FY2024 | INR | 10 | crore | consolidated", chunk_index=0)]
    answer = ResearchAnswer(
        status="unverified",
        answer_text="Revenue growth is 50",
        claims=[
            Claim(
                claim_id="bad",
                text="Revenue growth is 50",
                kind="derived_calculation",
                evidence_ids=["missing"],
                metric="revenue_growth",
                value=Decimal("50"),
            )
        ],
    )
    plan = ResearchPlan(task_type="financial_calculation", needs_financial=True, metrics=["revenue_growth"], queries=["revenue growth"])
    result = evaluate_answer(
        question="What was revenue growth?",
        plan=plan,
        answer=answer,
        evidence=evidence,
        verification={"hard_failures": ["invalid_evidence_identifier"], "unsupported_claims": [], "validation_failures": ["bad id"]},
        rules=rules,
    )
    assert result.passed is False
    assert result.overall_score >= 0
