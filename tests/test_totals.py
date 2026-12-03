from decimal import Decimal

from invoices.totals import subtotal, total_with_vat


def test_subtotal() -> None:
    assert subtotal([Decimal("10"), Decimal("5.5")]) == Decimal("15.5")


def test_total_with_vat() -> None:
    assert total_with_vat([Decimal("100")]) == Decimal("119.00")
