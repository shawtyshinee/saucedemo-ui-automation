from selenium.webdriver.common.by import By
from pydantic import SecretStr

from src.models import User
from src.pages import BasePage
from src.core import Locator

__all__ = [
    "LoginPage"
]


class LoginPage(BasePage):
    PATH  = "/"

    _USERNAME_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="username"]')
    _PASSWORD_INPUT: Locator = (By.CSS_SELECTOR, '[data-test="password"]')
    _LOGIN_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="login-button"]')
    _ERROR_MESSAGE: Locator = (By.CSS_SELECTOR, '[data-test="error"]')
    _ERROR_BUTTON: Locator = (By.CSS_SELECTOR, '[data-test="error-button"]')

    def open(self, path: str = PATH) -> None:
        super().open(path)

    def enter_username(self, username: str) -> None:
        self.fill(self._USERNAME_INPUT, username)

    def enter_password(self, password: SecretStr) -> None:
        self.fill(
            self._PASSWORD_INPUT,
            password.get_secret_value(),
        )

    def click_login(self) -> None:
        self.click(self._LOGIN_BUTTON)

    def login(self, user: User) -> None:
        self.enter_username(user.username)
        self.enter_password(user.password)
        self.click_login()

    def error_message(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_visible(self._ERROR_MESSAGE)

    def dismiss_error(self) -> None:
        self.click(self._ERROR_BUTTON)
        self.wait_for_inivisibility(self._ERROR_MESSAGE)

    def is_loaded(self) -> bool:
        return (
            self.is_visible(self._USERNAME_INPUT)
            and self.is_visible(self._PASSWORD_INPUT)
            and self.is_visible(self._LOGIN_BUTTON)
        )
