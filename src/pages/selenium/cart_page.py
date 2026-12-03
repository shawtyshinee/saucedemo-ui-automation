from decimal import Decimal

from selenium.webdriver.common.by import By

from src.components import CartItem
from src.core.types import Locator
from src.models import CartProduct
from src.pages import AuthenticatedPage

__all__ = [
    "CartPage"
]


class CartPage(AuthenticatedPage):
    PATH = "/cart.html"

    _TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    _CART_LIST: Locator = (By.CSS_SELECTOR, '[data-test="cart-list"]')
    _CONTINUE_SHOPPING_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="continue-shopping"]')
    _CHECKOUT_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="checkout"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._CART_LIST)
            and self.get_title() == "Your Cart"
        )

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def get_cart_items(self) -> list[CartItem]:
        self.find_element(self._CART_LIST)
        return [
            CartItem(element, self._config.timeout) for element in self.find_elements(CartItem.ROOT)
        ]

    def get_products(self) -> list[CartProduct]:
        return [item.get_product_data() for item in self.get_cart_items()]

    def get_product_names(self) -> list[str]:
        return [item.name for item in self.get_cart_items()]

    def get_product_by_name(self, name: str) -> CartItem:
        for item in self.get_cart_items():
            if item.name == name:
                return item

        raise LookupError(f"Product not found in cart: {name}")

    def get_product_count(self) -> int:
        return len(self.get_cart_items())

    def get_total_quantity(self) -> int:
        return sum(item.quantity for item in self.get_cart_items())

    def get_total_price(self) -> Decimal:
        return sum(
            (product.total_price for product in self.get_products()),
            start=Decimal("0.00"),
        )

    def is_empty(self) -> bool:
        return self.get_product_count() == 0

    def contains_product(self, name: str) -> bool:
        return name in self.get_product_names()

    def remove_product(self, name: str) -> None:
        self.get_product_by_name(name).remove()

    def open_product(self, name: str) -> None:
        self.get_product_by_name(name).open_product()

    def continue_shopping(self) -> None:
        self.click(self._CONTINUE_SHOPPING_BUTTON)

    def checkout(self) -> None:
        self.click(self._CHECKOUT_BUTTON)

    def wait_for_product_count(self, expected: int) -> None:
        self._wait.until(
            lambda _: self.get_product_count() == expected,
            message=f"Cart product count did not become {expected}",
        )

    def wait_for_product_removal(self, name: str) -> None:
        self._wait.until(
            lambda _: not self.contains_product(name),
            message=f"Product was not removed from cart: {name}",
        )

    def wait_until_empty(self) -> None:
        self.wait_for_product_count(0)
