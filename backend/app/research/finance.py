"""Deterministic financial calculations. Models never invent these numbers."""

from decimal import Decimal, InvalidOperation
from typing import Optional


def to_decimal(value: object) -> Optional[Decimal]:
    """Parse a numeric value. None stays missing. Invalid input stays missing."""
    if value is None or value == "":
        return None
    if isinstance(value, Decimal):
        return value
    try:
        return Decimal(str(value).replace(",", "").replace("%", "").strip())
    except (InvalidOperation, ValueError):
        return None


def _ratio(numerator: Optional[Decimal], denominator: Optional[Decimal], scale: Decimal = Decimal(1)) -> Optional[Decimal]:
    if numerator is None or denominator is None:
        return None
    if denominator == 0:
        return None
    return (numerator / denominator) * scale


def revenue_growth(current: Optional[Decimal], prior: Optional[Decimal]) -> Optional[Decimal]:
    """Percent change. None if either input is missing or the prior period is zero."""
    if current is None or prior is None or prior == 0:
        return None
    return ((current - prior) / prior) * Decimal(100)


def profit_margin(profit: Optional[Decimal], revenue: Optional[Decimal]) -> Optional[Decimal]:
    """Profit / revenue as a percent."""
    return _ratio(profit, revenue, Decimal(100))


def debt_to_equity(debt: Optional[Decimal], equity: Optional[Decimal]) -> Optional[Decimal]:
    """Debt / equity. Undefined when equity is zero or missing."""
    return _ratio(debt, equity, Decimal(1))


def roe(net_income: Optional[Decimal], equity: Optional[Decimal]) -> Optional[Decimal]:
    """Return on equity as a percent."""
    return _ratio(net_income, equity, Decimal(100))


CALCULATORS = {
    "revenue_growth": revenue_growth,
    "profit_margin": profit_margin,
    "debt_to_equity": debt_to_equity,
    "roe": roe,
}
