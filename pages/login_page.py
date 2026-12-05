# page/login_page.py
from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def goto(self):
        self.page.goto("/")

    def input_username(self,username):
        self.username_input.fill(username)

    def input_password(self,password):
        self.password_input.fill(password)

    def click_login_button(self):
        self.login_button.click()

    def login(self, username, password):
        self.input_username(username)
        self.input_password(password)
        self.click_login_button()

    def get_error_text(self):
        return self.page.locator("[data-test='error']").text_content()