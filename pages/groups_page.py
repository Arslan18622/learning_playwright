from playwright.sync_api import expect
from pages.base_page import BasePage
from utils.helper import sorted_list, normalize, get_list
import pytest_check as check


class GroupsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # self.__group_name = None
        # self.__group_name_list = []
        self.__logo = page.get_by_role("link", name="logo")
        self.__toggle = page.locator("[data-test-id='toggleImg']")
        self.__btn_logout = page.get_by_role("button", name="Log out")
        self.__create_btn = page.locator("[data-test-id=\"primaryButton\"]")
        self.__group_name_txt = page.locator("[data-test-id=\"name\"]")
        self.__group_description = page.locator("[data-test-id=\"descriptionId\"]")
        self.__store_code = page.get_by_role("textbox", name="type or paste in").nth(1)
        self.__no_store_msg = page.get_by_role("heading", name="No stores found.")
        self.__store_list_item = page.get_by_role("listitem")
        self.__checkbox = page.get_by_role("listitem").get_by_label("")
        self.__left_btn = page.get_by_role("button", name="left")
        self.__save_btn = page.get_by_role("button", name="Save")
        self.__group_success_msg = page.get_by_text("Group created")
        self.__search_field = page.locator("[data-test-id=\"searchBar\"]")
        self.__newly_created_group =  page.locator("[data-test-id=\"searchBar\"]")
        self.__existing_created_group = page.locator("[data-test-id=\"searchBar\"]")
        self.__delete_btn = page.get_by_role("button", name="Delete")
        self.__yes_btn = page.get_by_role("button", name="Yes")
        self.__group_delete_msg = page.get_by_text("Group deleted")
        self.__sort_az_btn = page.locator("label").filter(has_text="A-Z")
        self.__sort_za_btn = page.locator("label").filter(has_text="Z-A")
        self.__group_list_items = page.locator("h1.capitalize.text-black.text-sm")
        self.__edit_desc_icon = page.locator("[data-test-id=\"editDescId\"]")
        self.__update_group_description = page.locator("[data-test-id=\"descriptionId\"]")
        self.__group_update_msg = page.get_by_text("Group updated")


    def get_searched_result_element(self, group_name:str):
        return self.page.get_by_role("heading", name=group_name)

    def get_searched_group_name_element(self, group_name:str):
        return self.page.locator("a").filter(has=self.get_searched_result_element(group_name))

    # def set_group_name(self,group_name):
    #     self.__group_name = group_name
    #
    # @property
    # def ele_searched_result(self):
    #     # return self.page.locator('h1.capitalize.text-black.text-sm').and_(self.page.get_by_text(self._group_name, exact=True))
    #     return self.page.get_by_role("heading", name=self.__group_name)
    #
    # @property
    # def ele_searched_group(self):
    #     return self.page.locator("a").filter(has=self.ele_searched_result)

    def verify_logo(self):
        expect(self.__logo).to_be_visible()

    def click_toggle(self):
        self._click(self.__toggle)

    def click_logout(self):
        self._click(self.__btn_logout)

    def click_create_btn(self):
        self._click(self.__create_btn)

    def enter_group_name(self, group_name: str):
        self._fill(self.__group_name_txt, group_name)

    def enter_group_description(self, group_description: str):
        self._fill(self.__group_description,group_description)

    def enter_store_code(self, store_code: str):
        self._fill(self.__store_code,store_code)

    def verify_store_search_results(self):
        expect(self.__store_list_item).to_be_visible()

    def click_checkbox(self):
        self._click(self.__checkbox)

    def click_left_btn(self):
        self._click(self.__left_btn)

    def click_save_btn(self):
        self._click(self.__save_btn)

    def verify_group_success_msg(self):
        # expect(self.__group_success_msg).to_have_text("Group created")
        check.equal(self._get_text(self.__group_success_msg), "Group created")

    def click_search_field(self):
        self._click(self.__search_field)

    def enter_newly_created_group(self, group_search_text: str):
        self._fill(self.__newly_created_group,group_search_text)

    def verify_group_by_name(self, group_name):
        expect(self.get_searched_result_element(group_name)).to_be_visible()

    def click_searched_group(self, group_name):
        expect(self.get_searched_group_name_element(group_name)).to_be_visible()
        self.get_searched_group_name_element(group_name).click()

    def click_delete_btn(self):
        self.__delete_btn.click()

    def click_yes_btn(self):
        self._click(self.__yes_btn)

    def verify_group_delete_msg(self):
        # expect(self.__group_delete_msg).to_have_text("Group deleted")
        check.equal(self._get_text(self.__group_delete_msg), "Group deleted")

    # def get_group_names(self):
    #     self.__group_name_list = [item.inner_text().strip().lower() for item in self.__group_list_items.all()]

    def verify_asc_order(self):
        self._click(self.__sort_az_btn)
        # self.get_group_names()
        asc_order_list = sorted_list(get_list(self.__group_list_items),'asc')
        check.equal(get_list(self.__group_list_items), asc_order_list) # Soft assertion

    def click_sort_za(self):
        self._click(self.__sort_za_btn)

    def verify_desc_order(self):
        self._click(self.__sort_za_btn)
        # self.get_group_names()
        asc_order_list = sorted_list(get_list(self.__group_list_items), 'desc')
        check.equal(get_list(self.__group_list_items), asc_order_list) # Soft assertion

    def click_edit_desc_icon(self):
        self._click(self.__edit_desc_icon)

    def enter_new_group_description(self, edit_group_description: str):
        self._fill(self.__update_group_description, edit_group_description)

    def verify_group_update_success_msg(self):
        # expect(self.__group_update_msg).to_have_text("Group updated")
        check.equal(self._get_text(self.__group_update_msg), "Group updated")




