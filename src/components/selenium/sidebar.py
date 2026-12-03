from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.components.selenium.base_component import BaseComponent
from src.core.types import Locator

__all__ = [
    "Sidebar"
]


class Sidebar(BaseComponent):
    ROOT: Locator = (By.CSS_SELECTOR, ".bm-menu-wrap")
    _ALL_ITEMS: Locator = (By.ID, "inventory_sidebar_link")
    _ABOUT: Locator = (By.ID, "about_sidebar_link")
    _LOGOUT: Locator = (By.ID, "logout_sidebar_link")
    _RESET_APP_STATE: Locator = (By.ID, "reset_sidebar_link")
    _CLOSE_BUTTON: Locator = (By.ID, "react-burger-cross-btn")

    def go_to_inventory(self) -> None:
        self.click(self._ALL_ITEMS)

    def go_to_about(self) -> None:
        self.click(self._ABOUT)

    def logout(self) -> None:
        self.click(self._LOGOUT)

    def reset_app_state(self) -> None:
        self.click(self._RESET_APP_STATE)

    def close(self) -> None:
        self.click(self._CLOSE_BUTTON)
        self._wait.until(
            EC.invisibility_of_element_located(self._ALL_ITEMS)
        )

    def wait_until_open(self) -> None:
        self._wait.until(
            EC.visibility_of_element_located(self._ALL_ITEMS)
        )

    def is_open(self) -> bool:
        return any(
            element.is_displayed() for element in self.find_elements(self._ALL_ITEMS)
        )
