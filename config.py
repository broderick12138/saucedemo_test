# config.py
BASE_URL = "https://www.saucedemo.com"
PASSWORD = "secret_sauce"

#全部测试账号
USER_DATA = [
    {"username": "standard_user", "password": PASSWORD ,"desc":"正常账号"},
    {"username": "locked_out_user", "password": PASSWORD ,"desc":"锁定账号"},
    {"username": "problem_user", "password": PASSWORD ,"desc":"存在各类UI功能bug的账号"},
    {"username": "performance_glitch_user", "password": PASSWORD ,"desc":"登录加载慢的账号"},
    {"username": "error_user", "password": PASSWORD ,"desc":"结算交互bug的账号"},
    {"username": "visual_user", "password": PASSWORD ,"desc":"UI视觉bug的账号"}
]