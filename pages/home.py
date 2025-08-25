from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.lbl_rider_panel = self.page.locator("#root")
        self.btn_logout = self.page.get_by_role("button", name="Logout")

    def verify_label(self):
        expect(self.lbl_rider_panel).to_contain_text("Riders Panell")

    def verify_logout(self):
        expect(self.btn_logout).to_be_visible()