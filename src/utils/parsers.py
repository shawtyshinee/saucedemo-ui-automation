from decimal import Decimal

__all__ = [
    "parse_price"
]


def parse_price(value: str) -> Decimal:
    return Decimal(
        value.strip().removeprefix("$").strip()
    )
