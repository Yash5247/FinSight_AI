"""Risk findings are sentences from evidence, not generated disclosures."""

from app.research.injection import visible_evidence_text
from app.research.models import Evidence, RiskFinding


def analyze_risks(evidence: list[Evidence], keywords: dict[str, list[str]]) -> list[RiskFinding]:
    findings: list[RiskFinding] = []
    seen: set[tuple[str, str]] = set()
    for item in evidence:
        text = visible_evidence_text(item.text)
        for sentence in _sentences(text):
            lowered = sentence.lower()
            for category, words in keywords.items():
                if any(word in lowered for word in words):
                    key = (category, item.evidence_id)
                    if key in seen:
                        continue
                    seen.add(key)
                    findings.append(
                        RiskFinding(
                            category=category,
                            text=sentence.strip()[:500],
                            evidence_id=item.evidence_id,
                            company_name=item.company_name,
                        )
                    )
                    break
    return findings


def _sentences(text: str) -> list[str]:
    parts = [part.strip() for part in text.replace("\n", " ").split(".")]
    return [f"{part}." for part in parts if len(part) > 20]
