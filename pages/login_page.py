from pages.base_page import BasePage


class LoginPage(BasePage):
    # @property
    # def txt_username(self):
    #     return self.page.get_by_role("textbox", name="Enter your username here")
    #
    # @property
    # def txt_password(self):
    #     return self.page.get_by_role("textbox", name="Enter your password here")
    #
    # @property
    # def btn_submit(self):
    #     return self.page.get_by_role("button", name="Log In")

    def __init__(self, page):
        super().__init__(page)
        self.txt_username = self.page.get_by_role("textbox", name="Enter your username here")
        self.txt_password = self.page.get_by_role("textbox", name="Enter your password here")
        self.btn_submit = self.page.get_by_role("button", name="Log In")

    def login(self, username: str, password: str):
        self.txt_username.fill(username)
        self.txt_password.fill(password)
        self.btn_submit.click()