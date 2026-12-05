# SauceDemo 自动化测试项目

基于 **Playwright + pytest** 的 Web UI 自动化测试实践项目，测试站点为 [saucedemo.com](https://www.saucedemo.com)。采用 Page Object（页面对象）模式组织代码，配套 89 条手工测试用例文档与执行报告。

## 项目结构

```
saucedemo_test/
├── config.py                 # 站点地址、公共密码、测试账号数据
├── requirements.txt          # 依赖清单
├── report.html               # 最近一次 pytest-html 执行报告（本地生成，不入库）
├── pages/                    # 页面对象层
│   ├── login_page.py         # 登录页
│   ├── inventory_page.py     # 商品列表页（加购、排序、菜单、退出）
│   ├── cart_page.py          # 购物车页
│   └── checkout_page.py      # 结算流程
├── tests/                    # 测试用例层
│   ├── conftest.py           # 浏览器启动/关闭、登录页 fixture
│   ├── test_login.py         # 6 类账号的登录场景（参数化）
│   ├── test_inventory.py     # 加购角标、商品排序
│   └── test_e2e_order.py     # 登录→加购→结算→下单 全链路
├── assets/
│   └── style.css             # 报告样式
└── docs/
    ├── 测试用例.md            # 89 条用例（可直接在 GitHub 预览）
    └── 测试用例.xlsx          # 用例原始表格
```

## 技术栈

| 组件 | 说明 |
| --- | --- |
| Python 3.x | 运行环境 |
| Playwright 1.65 | 浏览器驱动，同步 API |
| pytest 9 | 测试框架，参数化与标记 |
| pytest-html 4 | HTML 测试报告 |

## 环境准备

```bash
# 1. 创建并激活虚拟环境
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 2. 安装依赖
pip install -r requirements.txt

# 3. 安装浏览器
playwright install chromium
```

## 运行测试

```bash
pytest                                              # 运行全部用例
pytest tests/test_login.py -v                       # 运行单个文件
pytest -k "cart"                                    # 按关键字筛选
pytest --html=report.html --self-contained-html     # 生成 HTML 报告
```

`conftest.py` 中默认 `headless=False`（可见浏览器），改为 `True` 可在后台静默运行；窗口尺寸设为 1920×720。

## 测试账号

密码统一为 `secret_sauce`，账号定义在 `config.py` 的 `USER_DATA` 中：

| 账号 | 说明 |
| --- | --- |
| `standard_user` | 正常账号 |
| `locked_out_user` | 锁定账号，登录被拒 |
| `problem_user` | 存在各类 UI／功能 bug |
| `performance_glitch_user` | 登录与页面加载缓慢 |
| `error_user` | 结算交互存在 bug |
| `visual_user` | 页面视觉／布局异常 |

## 用例设计

共 89 条用例，覆盖 8 个模块：登录、商品列表、商品详情、购物车、结算下单、菜单与状态、兼容与安全、缺陷复现验证。

执行结果：**74 条通过，15 条失败**，其中「缺陷复现验证」模块 8 条里 7 条失败——这些是站点预置缺陷（如空购物车可生成空订单、切换账号后购物车数据未隔离），因此 `test_login.py` 中对 `problem_user`、`error_user`、`visual_user` 使用 `pytest.xfail` 标记为预期失败，避免污染真实缺陷信号。

详细用例与缺陷记录见 [docs/测试用例.md](docs/测试用例.md)。

## 已知缺陷

| 缺陷ID | 标题 | 严重等级 |
| --- | --- | --- |
| BUG-001 | 空购物车可直接生成空订单 | 严重 |
| BUG-002 | 切换账号后购物车数据未隔离，仍显示上一账号商品 | 严重 |

完整缺陷列表（含复现步骤、影响账号、复现率）见用例文档「缺陷记录」章节。