import pytest
from pages.login_page import LoginPage
from pages.groups_page import GroupsPage


class Pages:
    """Factory to initialize all page objects using a shared Playwright context."""
    def __init__(self, page):
        self.page = page

    @property
    def login(self) -> LoginPage:
        return LoginPage(self.page)

    @property
    def groups(self) -> GroupsPage:
        return GroupsPage(self.page)


# @pytest.fixture(scope="function")
# def pages(page):
#     """Provide all page objects for each test using the shared context."""
#     return Pages(page)
