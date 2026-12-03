import pytest

from src.pages import PageManager
from src.test_data.products import (
    DEFAULT_PRODUCT,
    DEFAULT_PRODUCTS,
)


pytestmark = pytest.mark.regression


def test_header_logo(multi_user_pages: PageManager) -> None:
    header = multi_user_pages.inventory.header

    assert header.get_logo_text() == "Swag Labs"


def test_open_sidebar(multi_user_pages: PageManager) -> None:
    sidebar = multi_user_pages.inventory.open_sidebar()

    assert sidebar.is_open()


def test_close_sidebar(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    sidebar = pages.inventory.open_sidebar()
    sidebar.close()

    assert not pages.inventory.sidebar.is_open()


def test_navigate_to_inventory_using_sidebar(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    pages.inventory.open_product(DEFAULT_PRODUCT)
    sidebar = pages.product.open_sidebar()
    sidebar.go_to_inventory()

    assert pages.inventory.is_loaded()


def test_navigate_to_cart_using_header(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    pages.inventory.header.open_cart()

    assert pages.cart.is_loaded()


def test_reset_application_state(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    for name in DEFAULT_PRODUCTS:
        pages.inventory.add_product_to_cart(name)

    pages.inventory.header.wait_for_cart_count(len(DEFAULT_PRODUCTS))

    sidebar = pages.inventory.open_sidebar()
    sidebar.reset_app_state()
    sidebar.close()

    pages.inventory.header.wait_for_cart_count(0)
    pages.inventory.header.open_cart()

    assert pages.cart.is_loaded()
    assert pages.cart.is_empty()


@pytest.mark.smoke
def test_logout_using_sidebar(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    pages.inventory.logout()

    assert pages.login.is_loaded()


@pytest.mark.negative
@pytest.mark.parametrize(
    "path", [
        "/inventory.html", "/inventory-item.html?id=4", "/cart.html", 
        "/checkout-step-one.html", "/checkout-step-two.html", "/checkout-complete.html"
    ],
    ids=[
        "inventory", "product-details", "cart", 
        "checkout-information", "checkout-overview", "checkout-complete"
    ]
)
def test_unauthorized_access_to_protected_page(pages: PageManager, path: str) -> None:
    pages.login.open(path)
    pages.login.wait_for_url(pages.login.PATH)

    assert pages.login.is_loaded()


@pytest.mark.negative
def test_protected_page_after_logout(authenticated_pages: PageManager) -> None:
    pages = authenticated_pages
    pages.inventory.logout()
    pages.login.wait_for_url(pages.login.PATH)
    pages.inventory.open()
    pages.login.wait_for_url(pages.login.PATH)

    assert pages.login.is_loaded()
