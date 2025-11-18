import pytest
from pages.constantcalculation_page import ConstantCalculationPage
from pages.login_page import LoginPage
from pages.groups_page import GroupsPage


"""Factory class to initialize and provide all page objects."""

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

    @property
    def constantcalculation(self) -> ConstantCalculationPage:
        return ConstantCalculationPage(self.page)

"""Fixture to provide all page objects for the current test."""
@pytest.fixture
def pages(page) -> Pages:
    return Pages(page)