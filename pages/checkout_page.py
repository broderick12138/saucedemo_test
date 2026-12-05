# page/checkout_page.py
from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://www.saucedemo.com/checkout-step-one.html"
        self.firtname_input = page.locator("[data-test='firstName']")
        self.lastname_input = page.locator("[data-test='lastName']")
        self.postal_input = page.locator("[data-test='postalCode']")
        self.continue_btn = page.locator("[data-test='continue']")
        self.cancel_btn = page.locator("[data-test='cancel']")
        self.finish_btn = page.locator("[data-test='finish']")
        self.back_home_btn = page.locator("[data-test='back-to-products']")
        self.complete_header = page.locator("[data-test='complete-header']")

    def goto_step1(self):
        self.page.goto(self.url)

    def fill_info(self,first,last,postal):
        """填写结算信息"""
        self.firtname_input.fill(first)
        self.lastname_input.fill(last)
        self.postal_input.fill(postal)

    def click_continue(self):
        """点击继续按钮"""
        self.continue_btn.click()

    def click_finish(self):
        """点击完成按钮，并等待订单完成页加载"""
        self.finish_btn.click()
        self.page.wait_for_url("**checkout-complete.html")

    def click_cancel(self):
        """点击取消按钮"""
        self.cancel_btn.click()

    def click_back_home(self):
        """点击返回首页按钮"""
        self.back_home_btn.click()

    def get_complete_header_text(self):
        """获取完成结算的header文本"""
        return self.complete_header.text_content()

    # 测试用例使用的调用名，保留别名以兼容原有写法
    def fill_checkout_info(self, first, last, postal):
        return self.fill_info(first, last, postal)

    def get_order_complete_text(self):
        return self.get_complete_header_text()