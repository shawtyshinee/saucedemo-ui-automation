from decimal import Decimal

from selenium.webdriver.common.by import By

from src.components import BaseComponent
from src.core.types import Locator
from src.models import CartProduct
from src.utils import parse_price

__all__ = [
    "CartItem"
]


class CartItem(BaseComponent):

    ROOT: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    _NAME: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _DESCRIPTION: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-desc"]')
    _PRICE: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    _QUANTITY: Locator = (By.CSS_SELECTOR, '[data-test="item-quantity"]')
    _REMOVE_BUTTON: Locator = (By.CSS_SELECTOR, 'button[data-test^="remove"]')

    @property
    def name(self) -> str:
        return self.get_text(self._NAME)

    @property
    def description(self) -> str:
        return self.get_text(self._DESCRIPTION)

    @property
    def price(self) -> Decimal:
        return parse_price(self.get_text(self._PRICE))

    @property
    def quantity(self) -> int:
        return int(self.get_text(self._QUANTITY))

    def remove(self) -> None:
        self.click(self._REMOVE_BUTTON)

    def open_product(self) -> None:
        self.click(self._NAME)

    def get_product_data(self) -> CartProduct:
        return CartProduct(
            name=self.name,
            description=self.description,
            price=self.price,
            quantity=self.quantity,
        )
