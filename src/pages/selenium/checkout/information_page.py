from selenium.webdriver.common.by import By

from src.core.types import Locator
from src.models import Customer
from src.pages import AuthenticatedPage

__all__ = [
    "CheckoutInformationPage"
]


class CheckoutInformationPage(AuthenticatedPage):
    PATH = "/checkout-step-one.html"

    _TITLE: Locator = (By.CSS_SELECTOR, '[data-test="title"]')
    _FIRST_NAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="firstName"]')
    _LAST_NAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="lastName"]')
    _POSTAL_CODE_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="postalCode"]')
    _CONTINUE_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="continue"]')
    _CANCEL_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="cancel"]')
    _ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, '[data-test="error"]')
    _ERROR_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="error-button"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._FIRST_NAME_INPUT)
            and self.is_visible(self._LAST_NAME_INPUT)
            and self.is_visible(self._POSTAL_CODE_INPUT)
            and self.get_title() == "Checkout: Your Information"
        )

    def get_title(self) -> str:
        return self.get_text(self._TITLE)

    def enter_first_name(self, first_name: str) -> None:
        self.fill(self._FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name: str) -> None:
        self.fill(self._LAST_NAME_INPUT, last_name)

    def enter_postal_code(self, postal_code: str) -> None:
        self.fill(self._POSTAL_CODE_INPUT, postal_code)

    def fill_customer_information(self, customer: Customer) -> None:
        self.enter_first_name(customer.first_name)
        self.enter_last_name(customer.last_name)
        self.enter_postal_code(customer.postal_code)

    def get_customer_information(self) -> Customer:
        return Customer(
            first_name=self.get_attribute(
                self._FIRST_NAME_INPUT, "value"
            ) or "",
            last_name=self.get_attribute(
                self._LAST_NAME_INPUT, "value"
            ) or "",
            postal_code=self.get_attribute(
                self._POSTAL_CODE_INPUT, "value"
            ) or "",
        )

    def continue_checkout(self) -> None:
        self.click(self._CONTINUE_BUTTON)

    def submit(self, customer: Customer) -> None:
        self.fill_customer_information(customer)
        self.continue_checkout()

    def cancel(self) -> None:
        self.click(self._CANCEL_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self._ERROR_MESSAGE)

    def dismiss_error(self) -> None:
        self.click(self._ERROR_BUTTON)
        self.wait_for_invisibility(self._ERROR_MESSAGE)
