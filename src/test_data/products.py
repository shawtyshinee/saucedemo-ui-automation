from decimal import Decimal

__all__ = [
    "PRODUCT_NAMES",
    "PRODUCT_PRICES",
    "DEFAULT_PRODUCT",
    "DEFAULT_PRODUCTS",
    "PRODUCT_COUNT",
    "TAX_RATE",
]


PRODUCT_NAMES: tuple[str, ...] = (
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
)

PRODUCT_PRICES: dict[str, Decimal] = {
    "Sauce Labs Backpack": Decimal("29.99"),
    "Sauce Labs Bike Light": Decimal("9.99"),
    "Sauce Labs Bolt T-Shirt": Decimal("15.99"),
    "Sauce Labs Fleece Jacket": Decimal("49.99"),
    "Sauce Labs Onesie": Decimal("7.99"),
    "Test.allTheThings() T-Shirt (Red)": Decimal("15.99"),
}

DEFAULT_PRODUCT = "Sauce Labs Backpack"

DEFAULT_PRODUCTS: tuple[str, ...] = (
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
)

PRODUCT_COUNT = len(PRODUCT_NAMES)

TAX_RATE = Decimal("0.08")
