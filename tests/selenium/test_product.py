import pytest

from src.pages import PageManager
from src.test_data.products import (
    DEFAULT_PRODUCT,
    PRODUCT_NAMES,
    PRODUCT_PRICES,
)


pytestmark = [pytest.mark.product, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.parametrize("product_name", PRODUCT_NAMES)
def test_open_product_details(multi_user_pages: PageManager, product_name: str) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(product_name)

    assert pages.product.is_loaded()
    assert pages.product.name == product_name


@pytest.mark.parametrize("product_name", PRODUCT_NAMES)
def test_product_data_consistency(multi_user_pages: PageManager, product_name: str) -> None:
    pages = multi_user_pages

    expected = pages.inventory.get_product_by_name(product_name).get_product_data()

    pages.inventory.open_product(product_name)

    actual = pages.product.get_product_data()

    assert actual.name == expected.name
    assert actual.description == expected.description
    assert actual.price == expected.price
    assert actual.image_src == expected.image_src


@pytest.mark.parametrize("product_name", PRODUCT_NAMES)
def test_product_details_price(multi_user_pages: PageManager, product_name: str) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(product_name)

    assert pages.product.price == PRODUCT_PRICES[product_name]


@pytest.mark.visual
@pytest.mark.parametrize("product_name", PRODUCT_NAMES)
def test_product_image_is_loaded(multi_user_pages: PageManager, product_name: str) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(product_name)

    assert pages.product.image_src
    assert pages.product.is_product_image_loaded()


@pytest.mark.smoke
def test_add_product_from_details(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(DEFAULT_PRODUCT)
    pages.product.add_to_cart()

    pages.product.header.wait_for_cart_count(1)

    assert pages.product.is_added_to_cart()
    assert pages.product.header.get_cart_count() == 1


def test_remove_product_from_details(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(DEFAULT_PRODUCT)

    pages.product.add_to_cart()
    pages.product.header.wait_for_cart_count(1)

    pages.product.remove_from_cart()
    pages.product.header.wait_for_cart_count(0)

    assert not pages.product.is_added_to_cart()
    assert pages.product.header.is_cart_empty()


def test_back_to_inventory(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(DEFAULT_PRODUCT)
    pages.product.back_to_inventory()

    assert pages.inventory.is_loaded()


def test_cart_state_is_preserved_on_product_page(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.add_product_to_cart(DEFAULT_PRODUCT)
    pages.inventory.header.wait_for_cart_count(1)

    pages.inventory.open_product(DEFAULT_PRODUCT)

    assert pages.product.is_added_to_cart()
    assert pages.product.header.get_cart_count() == 1


def test_cart_state_is_preserved_after_returning_to_inventory(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(DEFAULT_PRODUCT)

    pages.product.add_to_cart()
    pages.product.header.wait_for_cart_count(1)

    pages.product.back_to_inventory()

    assert pages.inventory.get_product_by_name(
        DEFAULT_PRODUCT
    ).is_added_to_cart()

    assert pages.inventory.header.get_cart_count() == 1


def test_open_cart_from_product_page(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    pages.inventory.open_product(DEFAULT_PRODUCT)

    pages.product.add_to_cart()
    pages.product.header.wait_for_cart_count(1)

    pages.product.header.open_cart()

    assert pages.cart.is_loaded()
    assert pages.cart.contains_product(DEFAULT_PRODUCT)
