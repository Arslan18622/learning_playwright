import pytest

from pages.groups_page import GroupsPage
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
def groups_page(page) -> GroupsPage:
    return GroupsPage(page)