from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.btnLogIn = page.locator("[data-test-id=\"primaryButton\"]")
        self.txt_username = page.get_by_role("textbox", name="Enter your email, phone, or")
        self.btnNext = page.get_by_role("button", name="Next")
        self.txt_password = page.get_by_role("textbox", name="Enter the password for ritest")
        self.btnSignIn = page.get_by_role("button", name="Sign in")
        self.btnYes = page.get_by_role("button", name="Yes")
        self.logout_message = page.get_by_text("Successfully logged out of Stockwise App")


    def click_login(self):
        self.btnLogIn.click()

    def enter_username(self, username):
        self.txt_username.fill(username)

    def enter_password(self, password):
        self.txt_password.fill(password)

    def click_next(self):
        self.btnNext.click()

    def click_sign_in(self):
        self.btnSignIn.click()

    def click_yes(self):
        self.btnYes.click()

    def verify_logout_message(self):
        expect(self.logout_message).to_have_text("Successfully logged out of Stockwise App")

    def login(self, base_url, user_name, password):
        self.navigate(base_url)
        self.click_login()
        self.enter_username(user_name)
        self.click_next()
        self.enter_password(password)
        self.click_sign_in()
        self.click_yes()
