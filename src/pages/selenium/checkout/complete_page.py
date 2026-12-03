from selenium.webdriver.common.by import By

from src.core.types import Locator
from src.pages import AuthenticatedPage

__all__ = [
    "CheckoutCompletePage"
]


class CheckoutCompletePage(AuthenticatedPage):
    PATH = "/checkout-complete.html"

    _TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    _COMPLETE_HEADER: Locator = (By.CSS_SELECTOR, '[data-test="complete-header"]')
    _COMPLETE_TEXT: Locator = (By.CSS_SELECTOR, '[data-test="complete-text"]')
    _COMPLETE_IMAGE: Locator = (By.CSS_SELECTOR, '[data-test="pony-express"]')
    _BACK_HOME_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="back-to-products"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._COMPLETE_HEADER)
            and self.is_visible(self._BACK_HOME_BUTTON)
            and self.get_title() == "Checkout: Complete!"
        )

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def get_confirmation_header(self) -> str:
        return self.get_text(self._COMPLETE_HEADER)

    def get_confirmation_message(self) -> str:
        return self.get_text(self._COMPLETE_TEXT)

    def get_confirmation_image_src(self) -> str:
        return self.get_attribute(
            self._COMPLETE_IMAGE, "src"
        ) or ""

    def is_confirmation_image_visible(self) -> bool:
        return self.is_visible(self._COMPLETE_IMAGE)

    def back_to_inventory(self) -> None:
        self.click(self._BACK_HOME_BUTTON)
