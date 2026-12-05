# page/cart_page.py
from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://www.saucedemo.com/cart.html"
        self.continue_shopping_btn = page.locator("[data-test='continue-shopping']")
        self.checkout_btn = page.locator("[data-test='checkout']")

    def goto_cart(self):
        self.page.goto(self.url)

    def click_continue_shopping(self):
        """点击继续购物按钮"""
        self.continue_shopping_btn.click()

    def click_checkout(self):
        """点击结算按钮"""
        self.checkout_btn.click()