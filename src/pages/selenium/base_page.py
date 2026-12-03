import typing as t
from urllib.parse import urljoin

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.core.config import TestConfig
from src.core.types import Locator

__all__ = [
    "BasePage"
]


class BasePage:
    def __init__(self, driver: WebDriver, config: TestConfig):
        self._driver = driver
        self._config = config
        self._wait = WebDriverWait(driver, config.timeout)

    def open(self, path: str = "") -> None:
        url = urljoin(str(self._config.base_url), path)
        self._driver.get(url)

    def find_element(self, locator: Locator) -> WebElement:
        return self._wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: Locator) -> t.List[WebElement]:
        return self._driver.find_elements(*locator)

    def wait_for_elements(self, locator: Locator) -> t.List[WebElement]:
        return self._wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: Locator) -> None:
        element = self._wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def fill(self, locator: Locator, value: str) -> None:
        element = self._wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(value)

    def get_text(self, locator: Locator) -> str:
        element = self._wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_attribute(self, locator: Locator, attribute: str) -> str | None:
        return self.find_element(locator).get_attribute(attribute)

    def is_visible(self, locator: Locator) -> bool:
        try:
            self._wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_for_inivisibility(self, locator: Locator) -> None:
        self._wait.until(EC.invisibility_of_element_located(locator))

    def wait_for_url(self, path: str) -> None:
        url = urljoin(str(self._config.base_url), path)
        self._wait.until(EC.url_to_be(url))

    def refresh(self) -> None:
        self._driver.refresh()

    def is_image_loaded(self, locator: Locator) -> bool:
        image = self.find_element(locator)

        return bool(
            self._driver.execute_script(
                """
                return arguments[0].complete
                    && arguments[0].naturalWidth > 0;
                """,
                image,
            )
        )

    @property
    def current_url(self) -> str:
        return self._driver.current_url

    @property
    def title(self) -> str:
        return self._driver.title
