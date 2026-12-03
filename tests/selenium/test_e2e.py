from decimal import Decimal, ROUND_HALF_UP

import pytest

from src.models import User
from src.pages import PageManager
from src.test_data.customers import DEFAULT_CUSTOMER
from src.test_data.messages import CheckoutConfirmation
from src.test_data.products import (
    DEFAULT_PRODUCT,
    DEFAULT_PRODUCTS,
    PRODUCT_NAMES,
    PRODUCT_PRICES,
    TAX_RATE
)
from src.test_data.users import AUTHENTICATED_USERS


pytestmark = [pytest.mark.e2e, pytest.mark.regression]


@pytest.mark.smoke
@pytest.mark.parametrize("user", AUTHENTICATED_USERS, ids=lambda user: user.username)
@pytest.mark.parametrize("product_names", [pytest.param((DEFAULT_PRODUCT,), id="single-product"),
                                           pytest.param(DEFAULT_PRODUCTS, id="multiple-products"),
                                           pytest.param(PRODUCT_NAMES, id="all-products")]
)
def test_complete_purchase(pages: PageManager, user: User, product_names: tuple[str, ...]) -> None:
    # Authentication
    pages.login.open()
    pages.login.login(user)
    
    assert pages.inventory.is_loaded()
    # Add products
    for name in product_names:
        pages.inventory.add_product_to_cart(name)
    pages.inventory.header.wait_for_cart_count(len(product_names))
    # Cart
    pages.inventory.header.open_cart()
    
    assert pages.cart.is_loaded()
    cart_products = pages.cart.get_products()
    
    assert sorted(product.name for product in cart_products) == sorted(product_names)
    assert pages.cart.get_total_quantity() == len(product_names)
    
    expected_subtotal = sum(
        (PRODUCT_PRICES[name] for name in product_names),
        start=Decimal("0.00")
    )
    
    assert pages.cart.get_total_price() == expected_subtotal
    # Customer information
    pages.cart.checkout()
    
    assert pages.checkout_information.is_loaded()
    
    pages.checkout_information.submit(DEFAULT_CUSTOMER)
    # Order overview
    assert pages.checkout_overview.is_loaded()
    
    order = pages.checkout_overview.get_order()
    
    assert sorted(order.products, key=lambda product: product.name) == sorted(cart_products, key=lambda product: product.name)

    expected_tax = (expected_subtotal * TAX_RATE).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    assert order.summary.subtotal == expected_subtotal
    assert order.summary.tax == expected_tax
    assert order.summary.total == expected_subtotal + expected_tax

    # Finish order
    pages.checkout_overview.finish()

    assert pages.checkout_complete.is_loaded()
    assert pages.checkout_complete.get_confirmation_header() == (CheckoutConfirmation.HEADER)
    assert pages.checkout_complete.header.is_cart_empty()

    # Return to inventory
    pages.checkout_complete.back_to_inventory()

    assert pages.inventory.is_loaded()
    assert pages.inventory.header.is_cart_empty()


def test_purchase_from_product_details(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    pages.inventory.open_product(DEFAULT_PRODUCT)

    assert pages.product.is_loaded()

    pages.product.add_to_cart()
    pages.product.header.wait_for_cart_count(1)
    pages.product.header.open_cart()

    assert pages.cart.contains_product(DEFAULT_PRODUCT)

    pages.cart.checkout()
    pages.checkout_information.submit(DEFAULT_CUSTOMER)

    assert pages.checkout_overview.is_loaded()

    assert pages.checkout_overview.get_subtotal() == (PRODUCT_PRICES[DEFAULT_PRODUCT])

    pages.checkout_overview.finish()

    assert pages.checkout_complete.is_loaded()
    assert pages.checkout_complete.header.is_cart_empty()


def test_cancel_checkout_and_complete_purchase(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages
    pages.inventory.add_product_to_cart(DEFAULT_PRODUCT)
    pages.inventory.header.wait_for_cart_count(1)
    pages.inventory.header.open_cart()
    pages.cart.checkout()
    pages.checkout_information.cancel()

    assert pages.cart.is_loaded()
    assert pages.cart.contains_product(DEFAULT_PRODUCT)

    pages.cart.checkout()
    pages.checkout_information.submit(DEFAULT_CUSTOMER)

    assert pages.checkout_overview.is_loaded()

    pages.checkout_overview.finish()

    assert pages.checkout_complete.is_loaded()
    assert pages.checkout_complete.header.is_cart_empty()


def test_modify_cart_before_purchase(multi_user_pages: PageManager) -> None:
    pages = multi_user_pages

    for name in DEFAULT_PRODUCTS:
        pages.inventory.add_product_to_cart(name)

    pages.inventory.header.wait_for_cart_count(len(DEFAULT_PRODUCTS))
    pages.inventory.header.open_cart()

    removed_product = DEFAULT_PRODUCTS[0]
    remaining_product = DEFAULT_PRODUCTS[1]

    pages.cart.remove_product(removed_product)
    pages.cart.wait_for_product_removal(removed_product)

    assert pages.cart.get_product_names() == [remaining_product]

    pages.cart.checkout()
    pages.checkout_information.submit(DEFAULT_CUSTOMER)

    assert pages.checkout_overview.is_loaded()
    assert pages.checkout_overview.get_product_names() == [remaining_product]

    assert pages.checkout_overview.get_subtotal() == (PRODUCT_PRICES[remaining_product])

    pages.checkout_overview.finish()

    assert pages.checkout_complete.is_loaded()
