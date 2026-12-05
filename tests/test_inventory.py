# test/test_inventory.py
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config import PASSWORD

def test_add_cart_and_badge(page):
    """standard_user加购商品，角标校验"""
    login = LoginPage(page)
    login.login("standard_user", PASSWORD)
    inv = InventoryPage(page)
    inv.add_to_cart_by_name("Sauce Labs Backpack")
    badge_num = inv.get_cart_badge_num()
    assert badge_num == 1, f"购物车角标数量不正确，预期1，实际{badge_num}"

def test_sort_az(page):
    """排序A-Z"""
    login = LoginPage(page)
    login.login("standard_user", PASSWORD)
    inv = InventoryPage(page)
    inv.sort_by("az")