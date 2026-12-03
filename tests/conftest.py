import pytest

from src.core.config import TestConfig
from src.core.environment import get_environment


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("ui automation")

    group.addoption(
        "--base-url",
        action="store",
        default=None,
        help="Override application base URL",
    )

    group.addoption(
        "--browser",
        action="store",
        choices=("chrome", "firefox"),
        default="chrome",
        help="Browser used for UI tests",
    )

    group.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode",
    )

    group.addoption(
        "--timeout",
        action="store",
        type=float,
        default=10.0,
        help="Explicit wait timeout in seconds",
    )

    group.addoption(
        "--window-width",
        action="store",
        type=int,
        default=1920,
        help="Browser window width",
    )

    group.addoption(
        "--window-height",
        action="store",
        type=int,
        default=1080,
        help="Browser window height",
    )


@pytest.fixture(scope="session")
def config(pytestconfig: pytest.Config) -> TestConfig:
    env = get_environment()

    cli_base_url = pytestconfig.getoption("--base-url")

    return TestConfig(
        base_url=(
            cli_base_url
            if cli_base_url is not None
            else env.base_url
        ),
        browser=pytestconfig.getoption("--browser"),
        headless=pytestconfig.getoption("--headless"),
        timeout=pytestconfig.getoption("--timeout"),
        window_width=pytestconfig.getoption("--window-width"),
        window_height=pytestconfig.getoption("--window-height"),
    )
