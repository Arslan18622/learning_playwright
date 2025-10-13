from pages.base_page import BasePage
from pytest_check import check


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.__btnLogIn = page.locator("[data-test-id=\"primaryButton\"]")
        self.__txt_username = page.get_by_role("textbox", name="Enter your email, phone, or")
        self.__btnNext = page.get_by_role("button", name="Next")
        self.__txt_password = page.get_by_role("textbox", name="Enter the password for ritest")
        self.__btnSignIn = page.get_by_role("button", name="Sign in")
        self.__btnYes = page.get_by_role("button", name="Yes")
        self.__logout_message = page.get_by_text("Successfully logged out of Stockwise App")


    def click_login(self):
        self._click(self.__btnLogIn)

    def enter_username(self, username):
        self._fill(self.__txt_username,username)

    def enter_password(self, password):
        self._fill(self.__txt_password,password)

    def click_next(self):
        self._click(self.__btnNext)

    def click_sign_in(self):
        self._click(self.__btnSignIn)

    def click_yes(self):
        self._click(self.__btnYes)

    def verify_logout_message(self):
        check.equal(self._get_text(self.__logout_message),"Successfully logged out of Stockwise App")

    def login(self, base_url, username, password):
        self.navigate(base_url)
        self._click(self.__btnLogIn)
        self._fill(self.__txt_username,username)
        self._click(self.__btnNext)
        self._fill(self.__txt_password,password)
        self._click(self.__btnSignIn)
        self._click(self.__btnYes)
