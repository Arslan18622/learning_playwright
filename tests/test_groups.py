import time
from pytest_bdd import scenarios, given, when, then, parsers
from fixtures.page_objects import login_page, groups_page
from fixtures.json_data import group_data
from utils.helper import skip_if_scenario_failed

scenarios('../features/groups.feature')

#Step for pre-requisite check independent scenario
@given(parsers.parse('prerequisite scenario "{scenario_nodeid}" passed'))
def check_prerequisite_scenario(scenario_nodeid):
    # Call helper to skip the test if prerequisite failed
    skip_if_scenario_failed(scenario_nodeid)

@given("the user is logged in into the portal and on Groups page")
def user_is_logged_in(login_page,base_url, user_name, password):
    login_page.login(base_url, user_name, password)

@when("the user clicks on create button")
def click_create_btn(groups_page):
    groups_page.click_create_btn()


@when("the user enter the Group name")
def enter_group_name(groups_page, group_data):
    groups_page.enter_group_name(group_data["create_group"]["group_name"])
    time.sleep(1)

@when("the user enter the Group Description")
def enter_group_description(groups_page, group_data):
    groups_page.enter_group_description(group_data["create_group"]["group_description"])
    time.sleep(1)

@when("the user enter the store code")
def enter_store_code(groups_page, group_data):
    groups_page.enter_store_code(group_data["create_group"]["available_store_search"])
    time.sleep(1)

@then("the search results should be visible")
def verify_search_results(groups_page):
    groups_page.verify_store_search_results()

@then("the user select store")
def select_store(groups_page):
    groups_page.click_checkbox()
    time.sleep(1)

@then("the user clicks on the left icon")
def click_left(groups_page):
    groups_page.click_left_btn()
    time.sleep(1)


@then("the user clicks on the save button")
def click_save(groups_page):
    groups_page.click_save_btn()


@then("the user see success message for group creation")
def verify_group_created(groups_page):
    groups_page.verify_group_success_msg()
    time.sleep(1)

@when("the user clicks on the search field")
def click_search_field(groups_page):
    groups_page.click_search_field()

@then("the user enters the existing group name")
def enter_existing_group_name(groups_page, group_data):
    existing_search_group = group_data["group_search_term"]
    groups_page.enter_newly_created_group(existing_search_group)


@then("verify that existing group in search list")
def select_new_group(groups_page, group_data):
    time.sleep(1)
    group_name = group_data["group_search_term"]
    groups_page.set_group_name(group_name)
    groups_page.verify_group_by_name()

@then("the user enters the group name")
def enter_newly_created_group(groups_page, group_data):
    group_name = group_data["create_group"]["group_name"]
    groups_page.enter_newly_created_group(group_name)

@then("the user clicks on the searched group")
def click_searched_group(groups_page, group_data):
    new_group_name = group_data["create_group"]["group_name"]
    groups_page.set_group_name(new_group_name)
    groups_page.click_searched_group()

@then("the user clicks on the Delete button")
def click_delete_btn(groups_page):
    groups_page.click_delete_btn()

@then("the user clicks on the Yes button")
def click_yes_btn(groups_page):
    groups_page.click_yes_btn()

@then("the user see the success message for group deletion")
def verify_group_delete_msg(groups_page):
    groups_page.verify_group_delete_msg()

@then("verify the ascending order")
def verify_asc_order(groups_page):
    groups_page.verify_asc_order()

@when("the user clicks on the Z-A button")
def click_sort_za(groups_page):
    groups_page.click_sort_za()

@then("verify the descending order")
def verify_desc_order(groups_page):
    groups_page.verify_desc_order()

@then("the user clicks on the edit description icon")
def click_edit_desc_icon(groups_page):
    groups_page.click_edit_desc_icon()

@then("the user update the group description")
def enter_new_group_description(groups_page, group_data):
    groups_page.enter_new_group_description(group_data["edit_group_description"])

@then("the user see the success message for updated group")
def verify_group_updated(groups_page):
    groups_page.verify_group_update_success_msg()
