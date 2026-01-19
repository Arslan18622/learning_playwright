from playwright.sync_api import expect
from pytest_bdd import scenarios, given, when, then
#from pages.page_objects import pages
from utils.data_loader import constant_cal_data
import time

scenarios('../features/constant-calculation.feature')

@given("the user is logged in into the portal and on constant & calculation page")
def user_is_logged_in(pages,config):
    pages.groups.navigate(f"{config.base_url}/constant-calculation")
    pages.groups.wait_for_load_state("networkidle")
    #pages.login.login(f"{config.base_url}/", config.username, config.password)

# @when("the user clicks on the toggle button at the top left")
# def click_toggle_button(pages):
#     pages.constantcalculation.click_toggle()
#     time.sleep(1)
#
# @when("the user clicks on the constants & calculation")
# def click_constant_calculation_link(pages):
#     pages.constantcalculation.click_constant_calculation()
#     pages.constantcalculation.wait_for_load_state("networkidle")

@when("the user clicks on the attribute groups")
def click_attribute_groups(pages, constant_cal_data):
    # Use the new dynamic locator
    pages.constantcalculation.click_attribute_group(constant_cal_data["attribute_groups"])
    #time.sleep(1)

@when("the user clicks on the create button")
def click_create_btn(pages):
    pages.constantcalculation.click_const_create_btn()

@then("the user enters the value for the constant")
def enter_constant_value(pages, constant_cal_data):
    pages.constantcalculation.enter_const_value(constant_cal_data["create_constant"]["constant_value"])

@then("the user enters the description for the constant")
def click_constant_description(pages, constant_cal_data):
    pages.constantcalculation.enter_const_description(constant_cal_data["create_constant"]["constant_description"])


@then("the user clicks on the save button")
def click_save_btn(pages):
    pages.constantcalculation.click_save_btn()

@then("the user see the success message for constant creation")
def verify_constant_success_msg(pages):
    pages.constantcalculation.verify_const_success_msg()
    #time.sleep(1)

@when("the user clicks on the calculations tab")
def click_calculations_tab(pages):
    pages.constantcalculation.click_cal_tab()

@then("the user clicks on the Create button")
def click_calculation_create_btn(pages):
    pages.constantcalculation.click_cal_create_btn()

@then("the user enters the name of the calculation")
def enter_calculation_name(pages, constant_cal_data):
    pages.constantcalculation.enter_cal_name(constant_cal_data["create_calculation"]["calculation_name"])

@then("the user enters the description for the calculation")
def enter_calculation_description(pages, constant_cal_data):
    pages.constantcalculation.enter_cal_description(constant_cal_data["create_calculation"]["calculation_description"])
    #time.sleep(1)

@then("create a valid calculation formula")
def create_formula(pages, constant_cal_data):
    formula_steps = constant_cal_data["create_calculation"]["formula"]
    pages.constantcalculation.build_formula(formula_steps)

@then("the user see the success message for calculation creation")
def verify_calculation_success_msg(pages):
    pages.constantcalculation.verify_cal_success_msg()
    #time.sleep(1)

@when("the user clicks on the search field")
def click_constant_search(pages):
    pages.constantcalculation.click_const_search()

@then("the user enters the constant value")
def enter_constant_value_search(pages, constant_cal_data):
    constant_value = constant_cal_data["constant_search_term"]
    pages.constantcalculation.enter_const_value_search(constant_value)

@then("the user clicks on the searched constant")
def click_searched_constant(pages, constant_cal_data):
    new_constant_value = constant_cal_data["create_constant"]["constant_value"]
    pages.constantcalculation.click_searched_const(new_constant_value)

@then("the user update the constant description")
def enter_new_constant_description(pages, constant_cal_data):
    pages.constantcalculation.enter_new_const_description(constant_cal_data["edit_constant_description"])

@then("the user clicks yes button")
def click_yes_button(pages):
    pages.constantcalculation.click_yes_btn()

@then("the user see the success message for updated constant")
def verify_constant_update_msg(pages):
    pages.constantcalculation.verify_const_update_msg()