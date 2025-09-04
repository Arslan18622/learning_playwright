from playwright.sync_api import expect

from pages.base_page import BasePage


class GroupsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.logo = page.get_by_role("link", name="logo")
        self.toggle = page.locator("[data-test-id='toggleImg']")
        self.btn_logout = page.get_by_role("button", name="Log out")

    def verify_logo(self):
        expect(self.logo).to_be_visible()

    def click_toggle(self):
        self.toggle.click()

    def click_logout(self):
        self.btn_logout.click()