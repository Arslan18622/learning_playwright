
from pytest_bdd import scenarios, given, when, then
from fixtures.page_objects import login_page, home_page

scenarios('../features/login.feature')

@given("the user is on the Login page")
def i_on_login_page(login_page, base_url):
    login_page.navigate(f"{base_url}/")

@when("the user enters credentials")
def enter_valid_credentials(credentials,login_page):
    username, password = credentials
    login_page.login(username, password)
    login_page.wait_for_load_state('networkidle')

@then("that the rider panel label exists")
def verify_label(home_page):
    home_page.verify_label()

@then("the logout button is visible")
def verify_label(home_page):
    home_page.verify_logout()