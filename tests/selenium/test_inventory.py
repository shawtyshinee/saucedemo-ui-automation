import pytest

from src.pages.selenium.inventory_page import SortOption
from src.pages import PageManager
from src.test_data.products import (
    DEFAULT_PRODUCT,
    DEFAULT_PRODUCTS,
    PRODUCT_COUNT,
    PRODUCT_NAMES,
    PRODUCT_PRICES,
)


pytestmark = [pytest.mark.inventory, pytest.mark.regression]


@pytest.mark.smoke
def test_inventory_is_loaded(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    assert inventory.is_loaded()
    assert inventory.get_title() == "Products"


def test_product_count(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    assert inventory.get_product_count() == PRODUCT_COUNT


def test_product_names(multi_user_pages: PageManager) -> None:
    actual_names = multi_user_pages.inventory.get_product_names()

    assert sorted(actual_names) == sorted(PRODUCT_NAMES)


def test_product_prices(multi_user_pages: PageManager) -> None:
    products = multi_user_pages.inventory.get_products()

    actual_prices = {
        product.name: product.price
        for product in products
    }

    assert actual_prices == PRODUCT_PRICES


def test_product_descriptions_are_not_empty(multi_user_pages: PageManager) -> None:
    products = multi_user_pages.inventory.get_products()

    assert len(products) == PRODUCT_COUNT

    for product in products:
        assert product.description.strip(), (
            f"Empty description: {product.name}"
        )


def test_default_sort_option(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    assert inventory.get_selected_sort_option() == (
        SortOption.NAME_ASC
    )


@pytest.mark.parametrize(
        "sort_option,reverse", [
            pytest.param(SortOption.NAME_ASC, False, id="name-ascending"),
            pytest.param(SortOption.NAME_DESC, True, id="name-descending")
        ]
    )
def test_sort_products_by_name(multi_user_pages: PageManager, sort_option: SortOption, reverse: bool) -> None:
    inventory = multi_user_pages.inventory

    inventory.sort_products(sort_option)

    actual_names = inventory.get_product_names()
    expected_names = sorted(
        PRODUCT_NAMES,
        reverse=reverse,
    )

    assert inventory.get_selected_sort_option() == sort_option
    assert actual_names == expected_names


@pytest.mark.parametrize(
        "sort_option,reverse", [
            pytest.param(SortOption.PRICE_ASC, False, id="price-ascending"),
            pytest.param(SortOption.PRICE_DESC, True, id="price-descending")
        ]
    )
def test_sort_products_by_price(multi_user_pages: PageManager, sort_option: SortOption, reverse: bool) -> None:
    inventory = multi_user_pages.inventory
    inventory.sort_products(sort_option)

    actual_prices = [product.price for product in inventory.get_products()]

    expected_prices = sorted(PRODUCT_PRICES.values(), reverse=reverse,)

    assert inventory.get_selected_sort_option() == sort_option
    assert actual_prices == expected_prices


@pytest.mark.smoke
def test_add_product_to_cart(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    inventory.add_product_to_cart(DEFAULT_PRODUCT)

    inventory.header.wait_for_cart_count(1)

    assert inventory.get_product_by_name(
        DEFAULT_PRODUCT
    ).is_added_to_cart()

    assert inventory.header.get_cart_count() == 1


def test_add_multiple_products_to_cart(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    for name in DEFAULT_PRODUCTS:
        inventory.add_product_to_cart(name)

    inventory.header.wait_for_cart_count(
        len(DEFAULT_PRODUCTS)
    )

    for name in DEFAULT_PRODUCTS:
        assert inventory.get_product_by_name(
            name
        ).is_added_to_cart()

    assert inventory.header.get_cart_count() == len(
        DEFAULT_PRODUCTS
    )


def test_remove_product_from_cart(multi_user_pages: PageManager) -> None:
    inventory = multi_user_pages.inventory

    inventory.add_product_to_cart(DEFAULT_PRODUCT)
    inventory.header.wait_for_cart_count(1)

    inventory.remove_product_from_cart(DEFAULT_PRODUCT)
    inventory.header.wait_for_cart_count(0)

    assert not inventory.get_product_by_name(
        DEFAULT_PRODUCT
    ).is_added_to_cart()

    assert inventory.header.is_cart_empty()


@pytest.mark.visual
def test_product_images_are_present(multi_user_pages: PageManager) -> None:
    products = multi_user_pages.inventory.get_products()

    assert len(products) == PRODUCT_COUNT

    for product in products:
        assert product.image_src, (
            f"Missing image source: {product.name}"
        )


@pytest.mark.visual
def test_product_images_are_unique(multi_user_pages: PageManager) -> None:
    products = multi_user_pages.inventory.get_products()

    image_sources = [
        product.image_src
        for product in products
    ]

    assert len(image_sources) == PRODUCT_COUNT
    assert all(image_sources)
    assert len(set(image_sources)) == PRODUCT_COUNT, (
        "Different products have identical image sources"
    )
