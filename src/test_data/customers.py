from src.models import Customer

__all__ = [
    "DEFAULT_CUSTOMER"
    ]


DEFAULT_CUSTOMER = Customer(
    first_name="John",
    last_name="Smith",
    postal_code="10001",
)
