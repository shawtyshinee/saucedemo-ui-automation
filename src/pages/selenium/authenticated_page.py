from src.components.selenium.header import Header
from src.components.selenium.sidebar import Sidebar
from src.pages.selenium.base_page import BasePage

__all__ = [
    "AuthenticatedPage"
]


class AuthenticatedPage(BasePage):
    @property
    def header(self) -> Header:
        return Header(
            root=self.find_element(Header.ROOT),
            timeout=self._config.timeout,
        )

    @property
    def sidebar(self) -> Sidebar:
        return Sidebar(
            root=self.find_element(Sidebar.ROOT),
            timeout=self._config.timeout,
        )

    def open_sidebar(self) -> Sidebar:
        self.header.open_menu()
        sidebar = self.sidebar
        sidebar.wait_until_open()
        return sidebar

    def logout(self) -> None:
        self.open_sidebar().logout()
