# test/test_login.py
import pytest
from config import USER_DATA, PASSWORD
from pages.inventory_page import InventoryPage

@pytest.mark.parametrize("user", USER_DATA)
def test_login(page, login_page, user):
    username = user["username"]
    login_page.login(username,PASSWORD)

    if username == "locked_out_user":
        # 锁定账号，登录失败，断言错误提示信息
        assert "Sorry, this user has been locked out." in login_page.get_error_text()

    elif username == "performance_glitch_user":
        # 性能慢，允许xfail（预期运行慢但登录成功）
        inv_page = InventoryPage(page)
        inv_page.page.wait_for_url("**inventory.html",timeout=8000) # 等待页面跳转，最长8秒

    elif username == "problem_user":
        pytest.xfail("预置bug账号problem_user，存在加购、排序缺陷")

    elif username == "error_user":
        pytest.xfail("预置bug账号error_user，存在结算finish交互缺陷")
    elif username == "visual_user":
        pytest.xfail("预置bug账号visual_user，存在UI视觉缺陷")
    else:
        # standard_user正常账号，登录成功，断言跳转到inventory页面
        inv_page = InventoryPage(page)
        assert inv_page.url in page.url