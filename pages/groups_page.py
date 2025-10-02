import locale
import time

import pytest
from playwright.sync_api import expect
from pytest_bdd import scenario
from pages.base_page import BasePage


class GroupsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self._group_name = None
        self._group_name_list = []
        self.logo = page.get_by_role("link", name="logo")
        self.toggle = page.locator("[data-test-id='toggleImg']")
        self.btn_logout = page.get_by_role("button", name="Log out")
        self.create_btn = page.locator("[data-test-id=\"primaryButton\"]")
        self.group_name = page.locator("[data-test-id=\"name\"]")
        self.group_description = page.locator("[data-test-id=\"descriptionId\"]")
        self.store_code = page.get_by_role("textbox", name="type or paste in").nth(1)
        self.no_store_msg = page.get_by_role("heading", name="No stores found.")
        self.store_list_item = page.get_by_role("listitem")
        self.checkbox = page.get_by_role("listitem").get_by_label("")
        self.left_btn = page.get_by_role("button", name="left")
        self.save_btn = page.get_by_role("button", name="Save")
        self.group_success_msg = page.get_by_text("Group created")
        self.search_field = page.locator("[data-test-id=\"searchBar\"]")
        self.newly_created_group =  page.locator("[data-test-id=\"searchBar\"]")
        self.delete_btn = page.get_by_role("button", name="Delete")
        self.yes_btn = page.get_by_role("button", name="Yes")
        self.group_delete_msg = page.get_by_text("Group deleted")
        self.sort_az_btn = page.locator("label").filter(has_text="A-Z")
        self.sort_za_btn = page.locator("label").filter(has_text="Z-A")
        self.group_list_items = page.locator("h1.capitalize.text-black.text-sm")
        self.edit_desc_icon = page.locator("[data-test-id=\"editDescId\"]")
        self.update_group_description = page.locator("[data-test-id=\"descriptionId\"]")
        self.group_update_msg = page.get_by_text("Group updated")

    def set_group_name(self,group_name):
        self._group_name = group_name

    @property
    def ele_searched_result(self):
        # return self.page.locator('h1.capitalize.text-black.text-sm').and_(self.page.get_by_text(self._group_name, exact=True))
        return self.page.get_by_role("heading", name=self._group_name, exact=True)

    @property
    def ele_searched_group(self):
        return self.page.locator("a").filter(has=self.ele_searched_result)

    def verify_logo(self):
        expect(self.logo).to_be_visible()

    def click_toggle(self):
        self.toggle.click()

    def click_logout(self):
        self.btn_logout.click()

    def click_create_btn(self):
        self.create_btn.click()

    def enter_group_name(self, group_name: str):
        self.group_name.fill(group_name)

    def enter_group_description(self, group_description: str):
        self.group_description.fill(group_description)

    def enter_store_code(self, store_code: str):
        self.store_code.fill(store_code)

    def verify_store_search_results(self):
        expect(self.store_list_item).to_be_visible()

    def click_checkbox(self):
        self.checkbox.click()

    def click_left_btn(self):
        self.left_btn.click()

    def click_save_btn(self):
        self.save_btn.click()

    def verify_group_success_msg(self):
        expect(self.group_success_msg).to_have_text("Group created")

    def click_search_field(self):
        self.search_field.click()

    def enter_newly_created_group(self, group_search_text: str):
        self.newly_created_group.fill(group_search_text)

    def verify_group_by_name(self):
        expect(self.ele_searched_result).to_be_visible()

    def click_searched_group(self, group_name: str):
        expect(self.ele_searched_group).to_be_visible()
        self.ele_searched_group.click()

    def click_delete_btn(self):
        self.delete_btn.click()

    def click_yes_btn(self):
        self.yes_btn.click()

    def verify_group_delete_msg(self):
        expect(self.group_delete_msg).to_have_text("Group deleted")

    def get_group_names(self):
        self._group_name_list = [item.inner_text().strip().lower() for item in self.group_list_items.all()]

    def click_sort_az_and_verify(self):
        self.page.wait_for_timeout(2000)
        self.get_group_names()
        print("Ascending list: \n", self._group_name_list)
        locale.setlocale(locale.LC_ALL, "en_US.UTF-8")
        expected = sorted(self._group_name_list)
        print("Ascending list after sorting: \n", expected)
        assert self._group_name_list == expected

    def click_sort_za_and_verify(self):
        print("List before clicking Z-A",self._group_name_list)
        self.sort_za_btn.click()
        self.get_group_names()
        print("List After clicking Z-A",sorted(self._group_name_list, reverse=True))
        assert self._group_name_list == sorted(self._group_name_list, reverse=True)

    def click_edit_desc_icon(self):
        self.edit_desc_icon.click()

    def enter_new_group_description(self, edit_group_description: str):
        self.update_group_description.fill(edit_group_description)

    def verify_group_update_success_msg(self):
        expect(self.group_update_msg).to_have_text("Group updated")




