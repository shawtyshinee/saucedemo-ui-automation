from decimal import Decimal

import pytest

from src.pages import PageManager
from src.test_data.products import (
    DEFAULT_PRODUCT,
    DEFAULT_PRODUCTS,
    PRODUCT_PRICES,
)


pytestmark = [pytest.mark.cart, pytest.mark.regression]


@pytest.mark.smoke
def test_empty_cart(empty_cart_pages: PageManager) -> None:
    cart = empty_cart_pages.cart

    assert cart.is_loaded()
    assert cart.is_empty()
    assert cart.get_products() == []
    assert cart.get_product_count() == 0
    assert cart.get_total_quantity() == 0
    assert cart.get_total_price() == Decimal("0.00")
    assert cart.header.is_cart_empty()


@pytest.mark.smoke
def test_cart_contains_added_products(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    assert sorted(cart.get_product_names()) == sorted(DEFAULT_PRODUCTS)


def test_cart_product_count(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    assert cart.get_product_count() == len(DEFAULT_PRODUCTS)


def test_cart_product_quantity(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    products = cart.get_products()

    assert len(products) == len(DEFAULT_PRODUCTS)

    for product in products:
        assert product.quantity == 1

    assert cart.get_total_quantity() == len(DEFAULT_PRODUCTS)


def test_cart_product_prices(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    actual_prices = {
        product.name: product.price
        for product in cart.get_products()
    }

    expected_prices = {
        name: PRODUCT_PRICES[name]
        for name in DEFAULT_PRODUCTS
    }

    assert actual_prices == expected_prices


def test_cart_total_price(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    expected_total = sum(
        (PRODUCT_PRICES[name] for name in DEFAULT_PRODUCTS),
        start=Decimal("0.00")
    )

    assert cart.get_total_price() == expected_total


def test_cart_badge_count(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    assert cart.header.get_cart_count() == len(DEFAULT_PRODUCTS)
    assert cart.header.get_cart_count() == cart.get_total_quantity()


@pytest.mark.smoke
def test_remove_product_from_cart(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    product_to_remove = DEFAULT_PRODUCTS[0]
    remaining_products = DEFAULT_PRODUCTS[1:]

    cart.remove_product(product_to_remove)
    cart.wait_for_product_removal(product_to_remove)

    assert not cart.contains_product(product_to_remove)

    assert sorted(cart.get_product_names()) == sorted(remaining_products)

    assert cart.header.get_cart_count() == len(remaining_products)


def test_remove_all_products(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    cart.clear_cart()
    cart.wait_until_empty()

    assert cart.is_empty()
    assert cart.get_total_price() == Decimal("0.00")
    assert cart.header.is_cart_empty()


def test_continue_shopping(populated_cart_pages: PageManager) -> None:
    pages = populated_cart_pages

    pages.cart.continue_shopping()

    assert pages.inventory.is_loaded()


def test_open_product_from_cart(populated_cart_pages: PageManager) -> None:
    pages = populated_cart_pages

    pages.cart.open_product(DEFAULT_PRODUCTS[0])

    assert pages.product.is_loaded()
    assert pages.product.name == DEFAULT_PRODUCTS[0]


def test_cart_state_after_refresh(populated_cart_pages: PageManager) -> None:
    cart = populated_cart_pages.cart

    expected_products = cart.get_products()

    cart.refresh()

    assert cart.is_loaded()
    assert cart.get_products() == expected_products

    assert cart.header.get_cart_count() == len(DEFAULT_PRODUCTS)


def test_cart_state_after_navigation(populated_cart_pages: PageManager) -> None:
    pages = populated_cart_pages

    expected_products = pages.cart.get_products()

    pages.cart.continue_shopping()
    pages.inventory.header.open_cart()

    assert pages.cart.is_loaded()
    assert pages.cart.get_products() == expected_products


def test_readd_removed_product(populated_cart_pages: PageManager) -> None:
    pages = populated_cart_pages

    product_name = DEFAULT_PRODUCTS[0]

    pages.cart.remove_product(product_name)
    pages.cart.wait_for_product_removal(product_name)

    pages.cart.continue_shopping()

    pages.inventory.add_product_to_cart(product_name)

    pages.inventory.header.wait_for_cart_count(len(DEFAULT_PRODUCTS))

    pages.inventory.header.open_cart()

    assert sorted(pages.cart.get_product_names()) == sorted(DEFAULT_PRODUCTS)


def test_product_data_consistency_between_inventory_and_cart(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    expected = pages.inventory.get_product_by_name(DEFAULT_PRODUCT).get_product_data()

    pages.inventory.add_product_to_cart(DEFAULT_PRODUCT)
    pages.inventory.header.wait_for_cart_count(1)

    pages.inventory.header.open_cart()

    actual = pages.cart.get_product_by_name(DEFAULT_PRODUCT).get_product_data()

    assert actual.name == expected.name
    assert actual.description == expected.description
    assert actual.price == expected.price
    assert actual.quantity == 1


@pytest.mark.smoke
def test_proceed_to_checkout(populated_cart_pages: PageManager) -> None:
    pages = populated_cart_pages

    pages.cart.checkout()

    assert pages.checkout_information.is_loaded()
