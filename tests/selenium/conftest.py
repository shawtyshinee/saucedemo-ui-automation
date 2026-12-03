from collections.abc import Generator

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from src.core.browser import SeleniumBrowserFactory
from src.core.config import TestConfig
from src.models import User
from src.pages import PageManager
from src.test_data.users import (
    STANDARD_USER,
    AUTHENTICATED_USERS,
)
from src.test_data.products import DEFAULT_PRODUCTS
from src.test_data.customers import DEFAULT_CUSTOMER


@pytest.fixture(scope="function")
def driver(config: TestConfig) -> Generator[WebDriver, None, None]:
    browser = SeleniumBrowserFactory.create(config)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture(scope="function")
def pages(driver: WebDriver, config: TestConfig) -> PageManager:
    return PageManager(driver, config)


@pytest.fixture(scope="function")
def user(request: pytest.FixtureRequest) -> User:
    return getattr(request, "param", STANDARD_USER)


@pytest.fixture(scope="function", params=AUTHENTICATED_USERS, ids=lambda user: user.username)
def authenticated_user(request: pytest.FixtureRequest) -> User:
    return request.param


def _authenticate(pages: PageManager, user: User) -> PageManager:
    pages.login.open()
    pages.login.login(user)
    pages.inventory.wait_for_url(
        pages.inventory.PATH
    )
    return pages


@pytest.fixture(scope="function")
def authenticated_pages(pages: PageManager, user: User) -> PageManager:
    return _authenticate(pages, user)


@pytest.fixture(scope="function")
def multi_user_pages(pages: PageManager, authenticated_user: User) -> PageManager:
    return _authenticate(pages, authenticated_user)


@pytest.fixture
def empty_cart_pages(multi_user_pages: PageManager) -> PageManager:
    pages = multi_user_pages

    pages.inventory.header.open_cart()
    pages.cart.wait_for_url(pages.cart.PATH)

    return pages


@pytest.fixture
def populated_cart_pages(multi_user_pages: PageManager) -> PageManager:
    pages = multi_user_pages

    for name in DEFAULT_PRODUCTS:
        pages.inventory.add_product_to_cart(name)

    pages.inventory.header.wait_for_cart_count(
        len(DEFAULT_PRODUCTS)
    )

    pages.inventory.header.open_cart()
    pages.cart.wait_for_url(pages.cart.PATH)

    return pages

@pytest.fixture
def checkout_information_pages(
    populated_cart_pages: PageManager,
) -> PageManager:
    pages = populated_cart_pages

    pages.cart.checkout()

    pages.checkout_information.wait_for_url(
        pages.checkout_information.PATH
    )

    return pages


@pytest.fixture
def checkout_overview_pages(checkout_information_pages: PageManager) -> PageManager:
    pages = checkout_information_pages
    pages.checkout_information.submit(DEFAULT_CUSTOMER)
    pages.checkout_overview.wait_for_url(pages.checkout_overview.PATH)

    return pages


@pytest.fixture
def checkout_complete_pages(checkout_overview_pages: PageManager) -> PageManager:
    pages = checkout_overview_pages
    pages.checkout_overview.finish()
    pages.checkout_complete.wait_for_url(pages.checkout_complete.PATH)

    return pages
