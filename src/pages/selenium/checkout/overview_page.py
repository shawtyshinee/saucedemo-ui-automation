from decimal import Decimal

from selenium.webdriver.common.by import By

from src.components import CartItem
from src.core.types import Locator
from src.models import CartProduct, Order, OrderSummary
from src.pages import AuthenticatedPage
from src.utils.parsers import parse_price

__all__ = [
    "CheckoutOverviewPage"
]


class CheckoutOverviewPage(AuthenticatedPage):
    PATH = "/checkout-step-two.html"

    _TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    _CART_LIST: Locator = (By.CSS_SELECTOR, '[data-test="cart-list"]')
    _PAYMENT_INFORMATION: Locator = (By.CSS_SELECTOR, '[data-test="payment-info-value"]')
    _SHIPPING_INFORMATION: Locator = (By.CSS_SELECTOR, '[data-test="shipping-info-value"]')
    _SUBTOTAL: Locator = (By.CSS_SELECTOR, '[data-test="subtotal-label"]')
    _TAX: Locator = (By.CSS_SELECTOR, '[data-test="tax-label"]')
    _TOTAL: Locator = (By.CSS_SELECTOR, '[data-test="total-label"]')
    _FINISH_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="finish"]')
    _CANCEL_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="cancel"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._CART_LIST)
            and self.is_visible(self._FINISH_BUTTON)
            and self.get_title() == "Checkout: Overview"
        )

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def _get_cart_items(self) -> list[CartItem]:
        container = self.find_element(self._CART_LIST)
        return [
            CartItem(element, self._config.timeout)
            for element in container.find_elements(*CartItem.ROOT)
        ]

    def get_products(self) -> list[CartProduct]:
        return [
            item.get_product_data()
            for item in self._get_cart_items()
        ]

    def get_product_names(self) -> list[str]:
        return [
            item.name
            for item in self._get_cart_items()
        ]

    def get_product_count(self) -> int:
        return len(self._get_cart_items())

    def get_total_quantity(self) -> int:
        return sum(
            item.quantity
            for item in self._get_cart_items()
        )

    def get_payment_information(self) -> str:
        return self.get_text(self._PAYMENT_INFORMATION)

    def get_shipping_information(self) -> str:
        return self.get_text(self._SHIPPING_INFORMATION)

    def get_subtotal(self) -> Decimal:
        return parse_price(
            self.get_text(self._SUBTOTAL)
            .removeprefix("Item total:")
        )

    def get_tax(self) -> Decimal:
        return parse_price(
            self.get_text(self._TAX)
            .removeprefix("Tax:")
        )

    def get_total(self) -> Decimal:
        return parse_price(
            self.get_text(self._TOTAL)
            .removeprefix("Total:")
        )

    def get_order_summary(self) -> OrderSummary:
        return OrderSummary(
            subtotal=self.get_subtotal(),
            tax=self.get_tax(),
            total=self.get_total(),
        )

    def get_order(self) -> Order:
        return Order(
            products=tuple(self.get_products()),
            payment_information=self.get_payment_information(),
            shipping_information=self.get_shipping_information(),
            summary=self.get_order_summary(),
        )

    def finish(self) -> None:
        self.click(self._FINISH_BUTTON)

    def cancel(self) -> None:
        self.click(self._CANCEL_BUTTON)
