from playwright.sync_api import expect

from pages.base_page import BasePage


class GroupsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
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
        self.group_by_name = page.locator("[data-test-id='groupResultItem']")
        self.close_btn = page.get_by_role("button", name="Cancel")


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
        # If "No stores found." is visible, fail the test
        if self.no_store_msg.is_visible():
            raise AssertionError("❌ No stores found for the entered store code.")
        # Otherwise, confirm results exist
        expect(self.store_list_item).to_be_visible(timeout=5000)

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

    def select_group_by_name(self, group_name: str):
        # locate the group result dynamically by visible text
        group_locator = self.page.locator("[data-test-id='groupResultItem']").filter(has_text=group_name)
        expect(group_locator).to_be_visible()
        group_locator.click()

    def click_close_btn(self):
        self.close_btn.click()
