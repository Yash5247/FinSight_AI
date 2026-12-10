from decimal import Decimal

from app.research.finance import debt_to_equity, profit_margin, revenue_growth, roe


def test_revenue_growth():
    assert revenue_growth(Decimal("110"), Decimal("100")) == Decimal("10")


def test_missing_and_zero_denominator():
    assert revenue_growth(None, Decimal("10")) is None
    assert revenue_growth(Decimal("10"), Decimal("0")) is None
    assert profit_margin(Decimal("10"), Decimal("0")) is None
    assert debt_to_equity(Decimal("5"), None) is None
    assert roe(Decimal("5"), Decimal("0")) is None


def test_ratios():
    assert profit_margin(Decimal("25"), Decimal("100")) == Decimal("25")
    assert debt_to_equity(Decimal("2"), Decimal("4")) == Decimal("0.5")
    assert roe(Decimal("15"), Decimal("100")) == Decimal("15")
