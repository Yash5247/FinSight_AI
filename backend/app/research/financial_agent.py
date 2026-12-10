"""Extract figures and compute ratios. Missing inputs stay missing."""

import re
from decimal import Decimal
from typing import Optional

from app.research.finance import CALCULATORS, to_decimal
from app.research.injection import visible_evidence_text
from app.research.models import Calculation, Evidence, Figure

_PIPE = re.compile(
    r"(?P<name>revenue|net profit|profit|total debt|debt|equity|net income|shareholders equity)"
    r"\s*\|\s*(?P<period>FY\s?20\d{2}|20\d{2}|unknown)?"
    r"\s*\|\s*(?P<currency>INR|USD|EUR|unknown)?"
    r"\s*\|\s*(?P<value>-?\d+(?:\.\d+)?)"
    r"\s*\|\s*(?P<unit>crore|million|billion|percent|%)?"
    r"\s*\|\s*(?P<statement>standalone|consolidated|unknown)?",
    re.IGNORECASE,
)
_PROSE = re.compile(
    r"(?P<name>revenue|net profit|profit|total debt|debt|equity|net income)"
    r".{0,40}?(?P<period>FY\s?20\d{2}|20\d{2})"
    r".{0,20}?(?P<currency>INR|USD|Rs\.?|₹|\$)"
    r"\s*(?P<value>\d+(?:,\d{3})*(?:\.\d+)?)"
    r"\s*(?P<unit>crore|million|billion)?",
    re.IGNORECASE,
)

_NAME = {
    "revenue": "revenue",
    "net profit": "profit",
    "profit": "profit",
    "total debt": "debt",
    "debt": "debt",
    "equity": "equity",
    "shareholders equity": "equity",
    "net income": "net_income",
}


def _statement(text: str, explicit: Optional[str]) -> str:
    if explicit and explicit.lower() in {"standalone", "consolidated", "unknown"}:
        return explicit.lower()
    lowered = text.lower()
    if "standalone" in lowered:
        return "standalone"
    if "consolidated" in lowered:
        return "consolidated"
    return "unknown"


def extract_figures(evidence: list[Evidence]) -> list[Figure]:
    figures: list[Figure] = []
    for item in evidence:
        text = visible_evidence_text(item.text)
        for match in _PIPE.finditer(text):
            figures.append(_figure_from_match(match, item, text))
        if any(fig.evidence_id == item.evidence_id for fig in figures):
            continue
        for match in _PROSE.finditer(text):
            figures.append(_figure_from_match(match, item, text))
    return figures


def _figure_from_match(match: re.Match[str], item: Evidence, text: str) -> Figure:
    raw_name = re.sub(r"\s+", " ", match.group("name").lower()).strip()
    unit = (match.group("unit") or "").lower() or None
    if unit == "percent":
        unit = "%"
    currency = match.group("currency")
    if currency in {"Rs.", "Rs", "₹"}:
        currency = "INR"
    if currency == "$":
        currency = "USD"
    period = match.group("period")
    if period:
        period = period.upper().replace(" ", "")
    return Figure(
        name=_NAME.get(raw_name, raw_name),
        value=to_decimal(match.group("value")),
        currency=currency,
        unit=unit,
        period=period,
        statement=_statement(text, match.groupdict().get("statement")),  # type: ignore[arg-type]
        evidence_id=item.evidence_id,
        company_name=item.company_name,
    )


def _compatible(group: list[Figure]) -> Optional[str]:
    currencies = {fig.currency for fig in group if fig.currency}
    units = {fig.unit for fig in group if fig.unit}
    statements = {fig.statement for fig in group if fig.statement != "unknown"}
    if len(currencies) > 1 or len(units) > 1 or len(statements) > 1:
        return "inconsistent_period_or_unit"
    return None


def calculate(metrics: list[str], figures: list[Figure]) -> list[Calculation]:
    results: list[Calculation] = []
    for metric in metrics:
        results.append(_one(metric, figures))
    return results


def _pick(figures: list[Figure], name: str) -> list[Figure]:
    return [fig for fig in figures if fig.name == name and fig.value is not None]


def _one(metric: str, figures: list[Figure]) -> Calculation:
    if metric == "revenue_growth":
        rows = sorted(_pick(figures, "revenue"), key=lambda fig: fig.period or "")
        if len(rows) < 2:
            return Calculation(metric=metric, missing=True, error="missing", evidence_ids=[fig.evidence_id for fig in rows])
        prior, current = rows[0], rows[-1]
        problem = _compatible([prior, current])
        value = None if problem else CALCULATORS[metric](current.value, prior.value)
        return Calculation(
            metric=metric,
            value=value,
            missing=value is None,
            error=problem or ("zero_denominator" if prior.value == 0 else None),
            evidence_ids=[prior.evidence_id, current.evidence_id],
            currency=current.currency,
            unit="%",
            statement=current.statement if current.statement == prior.statement else "unknown",
            period_from=prior.period,
            period_to=current.period,
            company_name=current.company_name,
        )

    left_name, right_name = {
        "profit_margin": ("profit", "revenue"),
        "debt_to_equity": ("debt", "equity"),
        "roe": ("net_income", "equity"),
    }[metric]
    left = _pick(figures, left_name)
    right = _pick(figures, right_name)
    if not left or not right:
        return Calculation(
            metric=metric,
            missing=True,
            error="missing",
            evidence_ids=[fig.evidence_id for fig in left + right],
        )
    pair = [left[-1], right[-1]]
    problem = _compatible(pair)
    if left[-1].period and right[-1].period and left[-1].period != right[-1].period:
        problem = "inconsistent_period_or_unit"
    value = None if problem else CALCULATORS[metric](left[-1].value, right[-1].value)
    if value is None and not problem and right[-1].value == 0:
        problem = "zero_denominator"
    return Calculation(
        metric=metric,
        value=value,
        missing=value is None,
        error=problem,
        evidence_ids=[fig.evidence_id for fig in pair],
        currency=left[-1].currency,
        unit="%" if metric != "debt_to_equity" else "ratio",
        statement=left[-1].statement,
        period_from=left[-1].period,
        period_to=left[-1].period,
        company_name=left[-1].company_name,
    )


def format_value(value: Optional[Decimal]) -> str:
    if value is None:
        return "unavailable"
    return f"{value.quantize(Decimal('0.01'))}"
