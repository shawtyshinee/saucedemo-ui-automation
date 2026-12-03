__all__ = [
    "CheckoutError",
    "CheckoutConfirmation",
]


class CheckoutError:
    FIRST_NAME_REQUIRED = "Error: First Name is required"
    LAST_NAME_REQUIRED = "Error: Last Name is required"
    POSTAL_CODE_REQUIRED = "Error: Postal Code is required"


class CheckoutConfirmation:
    HEADER = "Thank you for your order!"

    MESSAGE = (
        "Your order has been dispatched, and will arrive "
        "just as fast as the pony can get there!"
    )
