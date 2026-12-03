from decimal import Decimal

VAT_RATE = Decimal("0.19")


def subtotal(amounts: list[Decimal]) -> Decimal:
    return sum(amounts, Decimal("0"))


def total_with_vat(amounts: list[Decimal]) -> Decimal:
    return (subtotal(amounts) * (1 + VAT_RATE)).quantize(Decimal("0.01"))
