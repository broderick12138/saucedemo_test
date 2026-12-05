# test/test_e2e_order.py
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config import PASSWORD

def test_e2e_complete_order(page):
    """标准用户下单流程"""
    # 登录
    login = LoginPage(page)
    login.login("standard_user", PASSWORD)

    # 加购商品
    inv_page = InventoryPage(page)
    inv_page.add_to_cart_by_name("Sauce Labs Backpack")
    inv_page.go_cart()  # 进入购物车页面

    # 进入购物车
    cart_page = CartPage(page)
    cart_page.click_checkout()  # 点击结算

    # 填写结算信息
    checkout = CheckoutPage(page)
    checkout.fill_checkout_info("Tom", "Lee", "510000")
    checkout.click_continue()

    # 完成订单
    checkout.click_finish()

    #断言订单成功文字
    assert "THANK YOU FOR YOUR ORDER" in checkout.get_order_complete_text().upper()