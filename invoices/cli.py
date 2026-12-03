import sys
from decimal import Decimal

from invoices.totals import subtotal, total_with_vat


def main() -> None:
    amounts = [Decimal(value) for value in sys.argv[1:]]
    print(f"Subtotal: {subtotal(amounts)}")
    print(f"Total with VAT: {total_with_vat(amounts)}")


if __name__ == "__main__":
    main()
