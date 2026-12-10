"""Build claims only from extracted evidence and deterministic calculations."""

from app.research.financial_agent import format_value
from app.research.injection import visible_evidence_text
from app.research.models import Calculation, Claim, Evidence, ResearchAnswer, ResearchPlan, RiskFinding


class DeterministicSynthesizer:
    """No model call. Used by tests and as the default grounded synthesizer."""

    async def synthesize(
        self,
        *,
        question: str,
        plan: ResearchPlan,
        evidence: list[Evidence],
        calculations: list[Calculation],
        risks: list[RiskFinding],
        feedback: str = "",
    ) -> ResearchAnswer:
        claims: list[Claim] = []
        if not evidence:
            return ResearchAnswer(
                status="abstained",
                answer_text="I cannot find this in the uploaded reports you can access.",
                claims=[],
            )

        for calc in calculations:
            if calc.missing or calc.value is None:
                claims.append(
                    Claim(
                        claim_id=f"calc-{calc.metric}-missing",
                        text=f"{calc.metric} cannot be computed ({calc.error or 'missing inputs'}).",
                        kind="uncertain",
                        evidence_ids=calc.evidence_ids,
                        metric=calc.metric,
                        company_name=calc.company_name,
                    )
                )
                continue
            claims.append(
                Claim(
                    claim_id=f"calc-{calc.metric}",
                    text=(
                        f"{calc.metric} is {format_value(calc.value)} {calc.unit or ''} "
                        f"for {calc.company_name or 'the company'} "
                        f"({calc.period_from or 'n/a'} to {calc.period_to or 'n/a'}, "
                        f"{calc.statement or 'statement not stated'})."
                    ).strip(),
                    kind="derived_calculation",
                    evidence_ids=calc.evidence_ids,
                    metric=calc.metric,
                    value=calc.value,
                    currency=calc.currency,
                    unit=calc.unit,
                    period=calc.period_to,
                    company_name=calc.company_name,
                )
            )

        if plan.needs_risk:
            for index, finding in enumerate(risks):
                claims.append(
                    Claim(
                        claim_id=f"risk-{index}",
                        text=finding.text,
                        kind="verified_fact",
                        evidence_ids=[finding.evidence_id],
                        company_name=finding.company_name,
                    )
                )

        if not claims:
            blob = " ".join(visible_evidence_text(item.text) for item in evidence).lower()
            terms = [word.strip("?.,").lower() for word in question.split() if len(word.strip("?.,")) > 3]
            stop = {"what", "was", "were", "this", "that", "with", "from", "about", "have", "does", "which", "when"}
            terms = [term for term in terms if term not in stop]
            if terms and not any(term in blob for term in terms):
                return ResearchAnswer(
                    status="abstained",
                    answer_text="The uploaded reports do not contain enough information to answer that.",
                    claims=[],
                )
            snippet = visible_evidence_text(evidence[0].text)[:280]
            claims.append(
                Claim(
                    claim_id="fact-0",
                    text=snippet,
                    kind="verified_fact",
                    evidence_ids=[evidence[0].evidence_id],
                    company_name=evidence[0].company_name,
                )
            )

        if "invalid evidence" in feedback.lower():
            valid = {item.evidence_id for item in evidence}
            claims = [claim for claim in claims if claim.evidence_ids and set(claim.evidence_ids) <= valid]

        lines = []
        for claim in claims:
            prefix = {"verified_fact": "Fact", "derived_calculation": "Calculation", "uncertain": "Uncertain"}[claim.kind]
            lines.append(f"{prefix}: {claim.text}")
        return ResearchAnswer(status="unverified", answer_text="\n".join(lines), claims=claims)
