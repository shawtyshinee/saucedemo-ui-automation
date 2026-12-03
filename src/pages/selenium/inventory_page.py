import typing as t
from enum import StrEnum

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from src.components import ProductCard
from src.models import Product
from src.pages import AuthenticatedPage
from src.core.types import Locator

__all__ = [
    "InventoryPage"
]


class SortOption(StrEnum):
    NAME_ASC = "az"
    NAME_DESC = "za"
    PRICE_ASC = "lohi"
    PRICE_DESC = "hilo"


class InventoryPage(AuthenticatedPage):
    PATH = "/inventory.html"

    _TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    _INVENTORY_LIST: Locator = (By.CSS_SELECTOR, '[data-test="inventory-list"]')
    _PRODUCT_CARDS: Locator = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    _SORT_DROPDOWN: Locator = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._INVENTORY_LIST)
            and self.get_title() == "Products"
        )

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def get_product_cards(self) -> t.List[ProductCard]:
        elements = self.wait_for_elements(self._PRODUCT_CARDS)
        return [ProductCard(element, self._config.timeout) for element in elements]

    def get_products(self) -> t.List[Product]:
        return [card.get_product_data() for card in self.get_product_cards()]

    def get_product_by_name(self, name: str) -> ProductCard:
        for card in self.get_product_cards():
            if card.name == name:
                return card
        raise LookupError(f"Product not found: {name}")

    def get_product_names(self) -> t.List[str]:
        return [card.name for card in self.get_product_cards()]

    def get_product_count(self) -> int:
        return len(self.get_product_cards())

    def sort_products(self, option: SortOption) -> None:
        dropdown = Select(self.find_element(self._SORT_DROPDOWN))
        dropdown.select_by_value(option.value)

    def get_selected_sort_option(self) -> SortOption:
        dropdown = Select(self.find_element(self._SORT_DROPDOWN))
        value = dropdown.first_selected_option.get_attribute("value")
        return SortOption(value)

    def add_product_to_cart(self, name: str) -> None:
        self.get_product_by_name(name).add_to_cart()

    def remove_product_from_cart(self, name: str) -> None:
        self.get_product_by_name(name).remove_from_cart()

    def open_product(self, name: str) -> None:
        self.get_product_by_name(name).open_product()

    def wait_for_product_order(self, expected_names: list[str]) -> None:
        self._wait.until(
            lambda _: self.get_product_names() == expected_names,
            message="Products were not sorted as expected",
        )
    