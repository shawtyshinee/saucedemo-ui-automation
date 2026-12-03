import pytest

from src.models import User
from src.pages import PageManager
from src.test_data.users import (
    STANDARD_USER,
    AUTHENTICATED_USERS,
    LOCKED_OUT_USER,
)


pytestmark = pytest.mark.login


@pytest.mark.smoke
@pytest.mark.parametrize("user", AUTHENTICATED_USERS, ids=lambda user: user.username)
def test_successful_login(pages: PageManager, user: User) -> None:
    pages.login.open()
    pages.login.login(user)

    assert pages.inventory.is_loaded()


@pytest.mark.negative
def test_locked_out_user(pages: PageManager) -> None:
    pages.login.open()
    pages.login.login(LOCKED_OUT_USER)

    assert pages.login.is_error_displayed()

    assert pages.login.get_error_message() == (
        "Epic sadface: Sorry, this user has been locked out."
    )

    assert pages.login.is_loaded()


@pytest.mark.negative
@pytest.mark.parametrize(
    "user,expected_error", [
        pytest.param(User(username="", password=STANDARD_USER.password), 
                     "Epic sadface: Username is required",
                     id="empty-username"),
        pytest.param(User(username=STANDARD_USER.username, password=""),
                     "Epic sadface: Password is required",
                     id="empty-password"),
        pytest.param(User(username="", password=""),
                     "Epic sadface: Username is required",
                     id="empty-credentials"),
        pytest.param(User(username=STANDARD_USER.username, password="wrong_password"),
                     "Epic sadface: Username and password do not match any user in this service",
                     id="invalid-password"),
        pytest.param(User(username="unknown_user", password=STANDARD_USER.password),
                     "Epic sadface: Username and password do not match any user in this service",
                     id="unknown-user"),
    ]
)
def test_invalid_credentials(pages: PageManager, user: User, expected_error: str) -> None:
    pages.login.open()
    pages.login.login(user)

    assert pages.login.is_error_displayed()
    assert pages.login.get_error_message() == expected_error
    assert pages.login.is_loaded()


@pytest.mark.smoke
def test_logout(authenticated_pages: PageManager) -> None:
    authenticated_pages.inventory.logout()

    assert authenticated_pages.login.is_loaded()
