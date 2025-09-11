import time

import pytest
from pytest_bdd import scenarios, given, when, then, scenario
from fixtures.page_objects import login_page, groups_page

scenarios('../features/login.feature')

@given("the user is on the Login page")
def i_on_login_page(login_page, base_url):
    login_page.navigate(f"{base_url}")

@when("the user clicks on Login with SSO button")
def click_login_with_sso_button(login_page):
    login_page.click_login()

@when("the user enters the email")
def enter_email(login_page, user_name):
    username = user_name
    login_page.enter_username(username)

@when("the user clicks on Next button")
def click_next_button(login_page):
    login_page.click_next()

@when("the user enters the password")
def enter_password(login_page, password):
    password = password
    login_page.enter_password(password)

@when("the user click on Sign in button")
def click_sign_in_button(login_page):
    login_page.click_sign_in()

@when("the user clicks on Yes button")
def click_yes_button(login_page):
    login_page.click_yes()

@then("the ASDA logo should be visible")
def verify_logo(groups_page):
    groups_page.verify_logo()

@then("the user clicks on the toggle at top left")
def click_toggle_button(groups_page):
    groups_page.click_toggle()
    time.sleep(3)

@then("the user clicks on logout")
def click_logout_button(groups_page):
    groups_page.click_logout()

@then("the user see the logout success message")
def verify_logout_message(login_page,page):
    login_page.verify_logout_message()
    page.pause()


