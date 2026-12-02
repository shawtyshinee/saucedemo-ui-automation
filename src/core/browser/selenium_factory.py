from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from src.core.config import TestConfig

__all__ = [
    "SeleniumBrowserFactory"
]


class SeleniumBrowserFactory:
    @staticmethod
    def create(config: TestConfig) -> WebDriver:
        match config.browser:
            case "chrome":
                driver = SeleniumBrowserFactory._create_chrome(config)
            case "firefox":
                driver = SeleniumBrowserFactory._create_firefox(config)
            case _:
                raise ValueError(f"Unsupported browser: {config.browser}")
        try:
            driver.set_window_size(
                config.window_width,
                config.window_height
            )
        except Exception:
            driver.quit()
            raise

    @staticmethod
    def _create_chrome(config: TestConfig) -> WebDriver:
        options = webdriver.ChromeOptions()
        if config.headless:
            options.add_argument("--headless=new")
        return webdriver.Chrome(options=options)

    @staticmethod
    def _create_firefox(config: TestConfig) -> WebDriver:
        options = webdriver.FirefoxOptions()
        if config.headless:
            options.add_argument("-headless")
        return webdriver.Firefox(options=options)
