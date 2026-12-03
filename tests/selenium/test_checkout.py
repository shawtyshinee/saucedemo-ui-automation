from decimal import Decimal, ROUND_HALF_UP

import pytest

from src.models import Customer
from src.pages import PageManager
from src.test_data.customers import DEFAULT_CUSTOMER
from src.test_data.messages import (
    CheckoutConfirmation,
    CheckoutError
)
from src.test_data.products import (
    DEFAULT_PRODUCTS,
    PRODUCT_PRICES,
    TAX_RATE
)


pytestmark = [pytest.mark.checkout, pytest.mark.regression]


# Checkout: Information
@pytest.mark.smoke
def test_checkout_information_is_loaded(checkout_information_pages: PageManager) -> None:
    information = checkout_information_pages.checkout_information

    assert information.is_loaded()


def test_checkout_customer_information(checkout_information_pages: PageManager) -> None:
    information = checkout_information_pages.checkout_information

    information.fill_customer_information(DEFAULT_CUSTOMER)

    assert information.get_customer_information() == (DEFAULT_CUSTOMER)


@pytest.mark.smoke
def test_submit_valid_customer_information(checkout_information_pages: PageManager) -> None:
    pages = checkout_information_pages

    pages.checkout_information.submit(DEFAULT_CUSTOMER)

    assert pages.checkout_overview.is_loaded()


@pytest.mark.negative
@pytest.mark.parametrize(
    "customer,expected_error", [
        pytest.param(
            Customer(first_name="", last_name="Smith", postal_code="10001"), CheckoutError.FIRST_NAME_REQUIRED,
            id="empty-first-name"),
        pytest.param(
            Customer(first_name="John", last_name="", postal_code="10001"), CheckoutError.LAST_NAME_REQUIRED,
            id="empty-last-name"),
        pytest.param(
            Customer(first_name="John", last_name="Smith", postal_code=""), CheckoutError.POSTAL_CODE_REQUIRED,
            id="empty-postal-code"),
        pytest.param(
            Customer(first_name="", last_name="", postal_code=""), CheckoutError.FIRST_NAME_REQUIRED,
            id="all-fields-empty"),
    ]
)
def test_required_customer_fields(checkout_information_pages: PageManager, customer: Customer, 
                                  expected_error: str) -> None:
    information = checkout_information_pages.checkout_information
    information.submit(customer)

    assert information.is_error_displayed()
    assert information.get_error_message() == expected_error
    assert information.is_loaded()


def test_dismiss_checkout_error(checkout_information_pages: PageManager) -> None:
    information = checkout_information_pages.checkout_information
    information.continue_checkout()

    assert information.is_error_displayed()

    information.dismiss_error()

    assert not information.is_error_displayed()


def test_correct_invalid_customer_information(checkout_information_pages: PageManager) -> None:
    pages = checkout_information_pages
    pages.checkout_information.continue_checkout()

    assert pages.checkout_information.is_error_displayed()

    pages.checkout_information.submit(DEFAULT_CUSTOMER)

    assert pages.checkout_overview.is_loaded()


def test_cancel_checkout_information(checkout_information_pages: PageManager) -> None:
    pages = checkout_information_pages
    pages.checkout_information.cancel()

    assert pages.cart.is_loaded()

    assert sorted(pages.cart.get_product_names()) == sorted(DEFAULT_PRODUCTS)


# Checkout: Overview
@pytest.mark.smoke
def test_checkout_overview_is_loaded(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview
    assert overview.is_loaded()


def test_checkout_overview_products(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview
    assert sorted(overview.get_product_names()) == sorted(DEFAULT_PRODUCTS)


def test_checkout_overview_product_prices(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview
    actual_prices = {
        product.name: product.price
        for product in overview.get_products()
    }
    expected_prices = {
        name: PRODUCT_PRICES[name]
        for name in DEFAULT_PRODUCTS
    }

    assert actual_prices == expected_prices


def test_checkout_overview_product_quantity(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview

    assert overview.get_product_count() == len(DEFAULT_PRODUCTS)
    assert overview.get_total_quantity() == len(DEFAULT_PRODUCTS)

    for product in overview.get_products():
        assert product.quantity == 1


def test_checkout_subtotal(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview
    expected_subtotal = sum(
        (PRODUCT_PRICES[name] for name in DEFAULT_PRODUCTS),
        start=Decimal("0.00")
    )

    assert overview.get_subtotal() == expected_subtotal


def test_checkout_tax(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview

    expected_subtotal = sum(
        (PRODUCT_PRICES[name] for name in DEFAULT_PRODUCTS),
        start=Decimal("0.00")
    )

    expected_tax = (expected_subtotal * TAX_RATE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    assert overview.get_tax() == expected_tax


def test_checkout_total(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview

    expected_subtotal = sum(
        (PRODUCT_PRICES[name] for name in DEFAULT_PRODUCTS),
        start=Decimal("0.00")
    )

    expected_tax = (expected_subtotal * TAX_RATE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    expected_total = expected_subtotal + expected_tax

    assert overview.get_total() == expected_total


def test_checkout_order_calculation_consistency(checkout_overview_pages: PageManager) -> None:
    order = checkout_overview_pages.checkout_overview.get_order()

    assert order.summary.subtotal == order.calculated_subtotal
    assert order.summary.total == order.calculated_total

    assert order.summary.total == (order.summary.subtotal + order.summary.tax)


def test_checkout_payment_information(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview

    assert overview.get_payment_information().strip()


def test_checkout_shipping_information(checkout_overview_pages: PageManager) -> None:
    overview = checkout_overview_pages.checkout_overview

    assert overview.get_shipping_information().strip()


def test_cancel_checkout_overview(checkout_overview_pages: PageManager) -> None:
    pages = checkout_overview_pages
    pages.checkout_overview.cancel()

    assert pages.inventory.is_loaded()

    assert pages.inventory.header.get_cart_count() == len(DEFAULT_PRODUCTS)

    for name in DEFAULT_PRODUCTS:
        assert pages.inventory.get_product_by_name(name).is_added_to_cart()


@pytest.mark.smoke
def test_finish_checkout(checkout_overview_pages: PageManager) -> None:
    pages = checkout_overview_pages
    pages.checkout_overview.finish()

    assert pages.checkout_complete.is_loaded()


# Checkout: Complete
@pytest.mark.smoke
def test_order_confirmation(checkout_complete_pages: PageManager) -> None:
    complete = checkout_complete_pages.checkout_complete

    assert complete.is_loaded()

    assert complete.get_confirmation_header() == (CheckoutConfirmation.HEADER)

    assert complete.get_confirmation_message() == (CheckoutConfirmation.MESSAGE)


@pytest.mark.visual
def test_order_confirmation_image(checkout_complete_pages: PageManager) -> None:
    complete = checkout_complete_pages.checkout_complete

    assert complete.is_confirmation_image_visible()
    assert complete.get_confirmation_image_src()


def test_cart_is_empty_after_checkout(checkout_complete_pages: PageManager) -> None:
    pages = checkout_complete_pages

    assert pages.checkout_complete.header.is_cart_empty()

    pages.checkout_complete.header.open_cart()

    assert pages.cart.is_loaded()
    assert pages.cart.is_empty()
    assert pages.cart.get_total_price() == Decimal("0.00")


def test_back_to_inventory_after_checkout(checkout_complete_pages: PageManager) -> None:
    pages = checkout_complete_pages

    pages.checkout_complete.back_to_inventory()

    assert pages.inventory.is_loaded()
    assert pages.inventory.header.is_cart_empty()

    for name in DEFAULT_PRODUCTS:
        assert not pages.inventory.get_product_by_name(name).is_added_to_cart()
