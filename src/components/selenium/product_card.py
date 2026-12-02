from decimal import Decimal

from selenium.webdriver.common.by import By

from src.components.selenium.base_component import BaseComponent
from src.models.product import Product
from src.pages.selenium.base_page import Locator

__all__ = [
    "ProductCard"
]


class ProductCard(BaseComponent):
    _NAME: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _DESCRIPTION: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-desc"]')
    _PRICE: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    _IMAGE: Locator = (By.CSS_SELECTOR, "img")
    _ADD_BUTTON: Locator = (By.CSS_SELECTOR, 'button[data-test^="add-to-cart"]')
    _REMOVE_BUTTON: Locator = (By.CSS_SELECTOR, 'button[data-test^="remove"]')

    @property
    def name(self) -> str:
        return self.get_text(self._NAME)

    @property
    def description(self) -> str:
        return self.get_text(self._DESCRIPTION)

    @property
    def price(self) -> Decimal:
        raw_price = self.get_text(self._PRICE)
        return Decimal(raw_price.removeprefix("$").strip())

    @property
    def image_src(self) -> str:
        return self.get_attribute(self._IMAGE, "src") or ""

    def add_to_cart(self) -> None:
        self.click(self._ADD_BUTTON)

    def remove_from_cart(self) -> None:
        self.click(self._REMOVE_BUTTON)

    def open_product(self) -> None:
        self.click(self._NAME)

    def is_added_to_cart(self) -> bool:
        return any(
            element.is_displayed()
            for element in self.find_elements(self._REMOVE_BUTTON)
        )

    def get_product_data(self) -> Product:
        return Product(
            name=self.name,
            description=self.description,
            price=self.price,
            image_src=self.image_src
        )
