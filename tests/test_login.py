from pytest_bdd import scenarios, given, when, then
from pages.page_objects import pages

scenarios('../features/login.feature')

@given("the user is on the Login page")
def i_on_login_page(pages,config):
    pages.login.navigate(f"{config.base_url}")

@when("the user clicks on Login with SSO button")
def click_login_with_sso_button(pages):
    pages.login.click_login()

@when("the user enters the email")
def enter_email(pages, config):
    # username = user_name
    pages.login.enter_username(config.username)

@when("the user clicks on Next button")
def click_next_button(pages):
    pages.login.click_next()

@when("the user enters the password")
def enter_password(pages, config):
    # password = config.password
    pages.login.enter_password(config.password)

@when("the user click on Sign in button")
def click_sign_in_button(pages):
    pages.login.click_sign_in()

@when("the user clicks on Yes button")
def click_yes_button(pages):
    pages.login.click_yes()

@then("the ASDA logo should be visible")
def verify_logo(pages,page):
    page.pause()
    pages.groups.verify_logo()

@then("the user clicks on the toggle at top left")
def click_toggle_button(pages):
    pages.groups.click_toggle()

@then("the user clicks on logout")
def click_logout_button(pages):
    pages.groups.click_logout()

@then("the user see the logout success message")
def verify_logout_message(pages):
    pages.login.verify_logout_message()


