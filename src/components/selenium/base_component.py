import typing as t

from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait

from pages.selenium.base_page import Locator

__all__ = [
    "BaseComponent"
]


class BaseComponent:
    def __init__(self, root: WebElement, timeout: float = 10.0):
        self._root = root
        self._wait = WebDriverWait(root, timeout)

    def find_element(self, locator: Locator) -> WebElement:
        return self._wait.until(
            lambda root: root.find_element(*locator)
        )

    def find_elements(self, locator: Locator) -> t.List[WebElement]:
        return self._root.find_elements(*locator)

    def get_text(self, locator: Locator) -> str:
        return self.find_element(locator).text

    def get_attribute(self, locator: Locator, attribute: str) -> str | None:
        return self.find_element(locator).get_attribute(attribute)

    def click(self, locator: Locator) -> None:
        def clickable(root: WebElement) -> WebElement | bool:
            element = root.find_element(*locator)
            if element.is_displayed() and element.is_enabled():
                return element
            return False
        self._wait.until(clickable).click()
