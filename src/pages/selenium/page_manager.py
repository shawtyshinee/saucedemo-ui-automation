from selenium.webdriver.remote.webdriver import WebDriver

from src.core import TestConfig

from src.pages import (
    LoginPage,
    InventoryPage,
    ProductPage,
    CartPage
)
from .checkout import (
    CheckoutInformationPage,
    CheckoutOverviewPage,
    CheckoutCompletePage
)

__all__ = ["PageManager"]


class PageManager:

    def __init__(self, driver: WebDriver, config: TestConfig):
        self.login = LoginPage(driver, config)
        self.inventory = InventoryPage(driver, config)
        self.product = ProductPage(driver, config)
        self.cart = CartPage(driver, config)

        self.checkout_information = CheckoutInformationPage(
            driver, config
        )
        self.checkout_overview = CheckoutOverviewPage(
            driver, config
        )
        self.checkout_complete = CheckoutCompletePage(
            driver, config
        )
