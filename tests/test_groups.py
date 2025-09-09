import time
from pytest_bdd import scenarios, given, when, then
from fixtures.page_objects import login_page, groups_page
from pages.groups_page import GroupsPage
from pages.login_page import LoginPage

scenarios('../features/groups.feature')

@given("the user is logged in into the portal and on Groups page")
def user_is_logged_in(page, base_url, user_name, password):
    login_page = LoginPage(page)
    groups_page = GroupsPage(page)
    login_page.navigate(base_url)
    login_page.login(user_name, password)
    return groups_page

@when("the user clicks on create button")
def click_create_btn(groups_page):
    groups_page.click_create_btn()


@when("the user enter the Group name")
def enter_group_name(groups_page, group_data):
    groups_page.enter_group_name(group_data["create_group"]["group_name"])
    time.sleep(2)

@when("the user enter the Group Description")
def enter_group_description(groups_page, group_data):
    groups_page.enter_group_description(group_data["create_group"]["group_description"])
    time.sleep(2)

@when("the user enter the store code")
def enter_store_code(groups_page, group_data):
    groups_page.enter_store_code(group_data["create_group"]["available_store_search"])
    time.sleep(2)

@then("the search results should be visible")
def verify_search_results(groups_page):
    groups_page.verify_store_search_results()

@then("the user select store")
def select_store(groups_page):
    groups_page.click_checkbox()
    time.sleep(2)

@then("the user clicks on the left icon")
def click_left(groups_page):
    groups_page.click_left_btn()
    time.sleep(2)


@then("the user clicks on the save button")
def click_save(groups_page, page):
    groups_page.click_save_btn()
    page.pause()


@then("the user see success message for group creation")
def verify_group_created(groups_page):
    groups_page.verify_group_success_msg()
    time.sleep(2)

@when("the user clicks on the search field")
def click_search_field(groups_page):
    groups_page.click_search_field()


@then("the user enters the group name")
def enter_newly_created_group(groups_page, group_data):
    group_name = group_data["create_group"]["group_name"]
    groups_page.enter_newly_created_group(group_name)


@then("the user selects the newly created group")
def select_new_group(groups_page, group_data):
    group_name = group_data["create_group"]["group_name"]
    groups_page.select_group_by_name(group_name)


@then("the user clicks on the close button")
def click_close_btn(groups_page):
    groups_page.click_close_btn()

