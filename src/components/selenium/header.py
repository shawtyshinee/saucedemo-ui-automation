from selenium.webdriver.common.by import By

from src.components.selenium.base_component import BaseComponent
from src.core.types import Locator

__all__ = [
    "Header"
]


class Header(BaseComponent):
    ROOT: Locator = (By.CSS_SELECTOR, '[data-test="primary-header"]')
    _LOGO: Locator = (By.CSS_SELECTOR, ".app_logo")
    _MENU_BUTTON: Locator = (By.ID, "react-burger-menu-btn")
    _CART_LINK: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
    _CART_BADGE: Locator = (By.CSS_SELECTOR, '[data-test="shopping-cart-badge"]')

    def get_logo_text(self) -> str:
        return self.get_text(self._LOGO)

    def open_menu(self) -> None:
        self.click(self._MENU_BUTTON)

    def open_cart(self) -> None:
        self.click(self._CART_LINK)

    def get_cart_count(self) -> int:
        badges = self.find_elements(self._CART_BADGE)
        if not badges:
            return 0
        return int(badges[0].text)

    def is_cart_empty(self) -> bool:
        return self.get_cart_count() == 0
