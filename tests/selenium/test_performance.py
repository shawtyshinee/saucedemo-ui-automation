from time import perf_counter

import pytest

from src.pages.selenium.inventory_page import SortOption
from src.pages import PageManager
from src.models import User
from src.test_data.performance import (
    LOGIN_TIMEOUT,
    INVENTORY_TIMEOUT,
    SORT_TIMEOUT
)
from src.test_data.products import (
    PRODUCT_COUNT, 
    PRODUCT_NAMES
)
from src.test_data.users import (
    STANDARD_USER,
    PERFORMANCE_GLITCH_USER
)


pytestmark = pytest.mark.performance


@pytest.mark.parametrize("user", [STANDARD_USER, PERFORMANCE_GLITCH_USER], ids=lambda user: user.username)
def test_login_response_time(pages: PageManager, user: User) -> None:
    pages.login.open()
    started_at = perf_counter()

    pages.login.login(user)
    pages.inventory.wait_for_url(pages.inventory.PATH)

    assert pages.inventory.is_loaded()

    elapsed = perf_counter() - started_at

    assert elapsed <= LOGIN_TIMEOUT, (
        f"Login took {elapsed:.2f}s; "
        f"expected <= {LOGIN_TIMEOUT:.2f}s"
    )


@pytest.mark.parametrize("user", [STANDARD_USER, PERFORMANCE_GLITCH_USER], indirect=True, ids=lambda user: user.username)
def test_inventory_loading_time(authenticated_pages: PageManager) -> None:
    inventory = authenticated_pages.inventory
    started_at = perf_counter()
    inventory.refresh()

    assert inventory.is_loaded()
    assert inventory.get_product_count() == PRODUCT_COUNT

    elapsed = perf_counter() - started_at

    assert elapsed <= INVENTORY_TIMEOUT, (
        f"Inventory loading took {elapsed:.2f}s; "
        f"expected <= {INVENTORY_TIMEOUT:.2f}s"
    )


@pytest.mark.parametrize("user", [STANDARD_USER, PERFORMANCE_GLITCH_USER], indirect=True, ids=lambda user: user.username)
def test_sorting_response_time(authenticated_pages: PageManager) -> None:
    inventory = authenticated_pages.inventory
    expected_names = sorted(PRODUCT_NAMES, reverse=True)

    started_at = perf_counter()
    inventory.sort_products(SortOption.NAME_DESC)

    inventory._wait.until(lambda _: inventory.get_product_names() == expected_names)
    elapsed = perf_counter() - started_at

    assert elapsed <= SORT_TIMEOUT, (
        f"Sorting took {elapsed:.2f}s; "
        f"expected <= {SORT_TIMEOUT:.2f}s"
    )
