# page/inventory_page.py
from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://www.saucedemo.com/inventory.html"
        self.sort_select = page.locator("[data-test='product-sort-container']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_icon = page.locator("[data-test='shopping-cart-link']")
        # 汉堡菜单
        self.menu_btn = page.locator("#react-burger-menu-btn")
        self.reset_btn = page.locator("[data-test='reset-sidebar-link']")
        self.logout_btn = page.locator("[data-test='logout-sidebar-link']")

    def goto_inventory(self):
        self.page.goto(self.url)

    def add_to_cart_by_name(self, product_name: str):
        self.page.locator(f"div.inventory_item:has-text('{product_name}') button[data-test^='add-to-cart']").click()

    def remove_from_cart_by_name(self, product_name: str):
        self.page.locator(f"div.inventory_item:has-text('{product_name}') button[data-test^='remove']").click()

    def get_cart_badge_num(self) -> int:
        """获取购物车角标数字"""
        return int(self.cart_badge.text_content())

    def sort_by(self, sort_value: str):
        """排序选项：az,za,lohi,hilo"""
        self.sort_select.select_option(value=sort_value)


    def open_menu(self):
        """打开汉堡菜单"""
        self.menu_btn.click()

    def reset_app_state(self):
        self.open_menu()
        self.reset_btn.click()

    def logout(self):
        self.open_menu()
        self.logout_btn.click()

    def go_cart(self):
        """进入购物车页面"""
        self.cart_icon.click()