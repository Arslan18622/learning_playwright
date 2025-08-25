from typing_extensions import Literal # If you're using Python 3.8 or earlier, you'll need to import Literal from typing_extensions instead:
from playwright.sync_api import Page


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