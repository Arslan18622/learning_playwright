import pytest

from pages.home import HomePage
from pages.login_page import LoginPage


@pytest.fixture
def login_page(page) -> LoginPage:
    return LoginPage(page)

@pytest.fixture
def home_page(page) -> HomePage:
    return HomePage(page)