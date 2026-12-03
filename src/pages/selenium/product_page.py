from decimal import Decimal

from selenium.webdriver.common.by import By

from src.models import Product
from src.pages import AuthenticatedPage
from src.utils import parse_price
from src.core.types import Locator

__all__ = [
    "ProductPage"
]


class ProductPage(AuthenticatedPage):

    PATH = "/inventory-item.html"

    _NAME: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    _DESCRIPTION: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-desc"]')
    _PRICE: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    _IMAGE: Locator = (By.CSS_SELECTOR, ".inventory_details_img")
    _ADD_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="add-to-cart"]')
    _REMOVE_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="remove"]')
    _BACK_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="back-to-products"]')

    def open_product(self, product_id: int) -> None:
        self.open(f"{self.PATH}?id={product_id}")

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._NAME)
            and self.is_visible(self._BACK_BUTTON)
        )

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
    def image_src(self) -> str:
        return self.get_attribute(self._IMAGE, "src") or ""

    def add_to_cart(self) -> None:
        self.click(self._ADD_BUTTON)

    def remove_from_cart(self) -> None:
        self.click(self._REMOVE_BUTTON)

    def is_added_to_cart(self) -> bool:
        return any(
            element.is_displayed()
            for element in self.find_elements(self._REMOVE_BUTTON)
        )

    def back_to_inventory(self) -> None:
        self.click(self._BACK_BUTTON)

    def get_product_data(self) -> Product:
        return Product(
            name=self.name,
            description=self.description,
            price=self.price,
            image_src=self.image_src,
        )

    def is_product_image_loaded(self) -> bool:
        return self.is_image_loaded(self._IMAGE)