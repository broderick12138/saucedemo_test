# test/conftest.py
import pytest
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from config import BASE_URL

@pytest.fixture(scope="function")
def page():
    """每个测试用例，启动浏览器，用完关闭"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # headless=False看得见浏览器；改成True后台运行
        context = browser.new_context(viewport={"width": 1920, "height": 720}) # 设置浏览器窗口大小
        page = context.new_page()
        page.goto(BASE_URL)
        yield page
        browser.close()

@pytest.fixture
def login_page(page):
    """登录页面对象"""
    return LoginPage(page)