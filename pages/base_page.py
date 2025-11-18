from typing_extensions import Literal # If you're using Python 3.8 or earlier, you'll need to import Literal from typing_extensions instead:
from playwright.sync_api import Page, Locator

from utils.ui_actions import safe_click, safe_fill, safe_wait_for_visible, safe_get_text, element_exists


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def get_title(self):
        return self.page.title()

    # If you're using a type checker like mypy or an IDE with type hints, you should declare the state parameter using Literal from the typing module:
    def wait_for_load_state(self, state:Literal["domcontentloaded", "load", "networkidle"] = "networkidle"):
        self.page.wait_for_load_state(state)

    # convenience wrappers to keep page objects small
    def _click(self, locator: Locator, **kwargs: object) -> None:
        return safe_click(locator, **kwargs)

    def _fill(self, locator: Locator, value: str, **kwargs):
        return safe_fill(locator, value, **kwargs)

    def _wait_visible(self, locator: Locator, **kwargs):
        return safe_wait_for_visible(locator, **kwargs)

    def _get_text(self, locator: Locator, **kwargs) -> str:
        return safe_get_text(locator, **kwargs)

    def _ele_exists(self, locator: Locator, **kwargs) -> bool:
        return element_exists(locator, **kwargs)