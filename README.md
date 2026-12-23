# 接口 + UI 自动化测试框架

基于 Python + Requests + Pytest + Playwright 搭建的自动化测试框架，覆盖 REST API 接口测试与 Web UI 核心链路测试。

![API Auto Test](https://github.com/1841093233/api-auto-demo/actions/workflows/test.yml/badge.svg)

## 技术栈

| 类别 | 技术 |
|---|---|
| 语言 | Python 3 |
| 测试框架 | Pytest |
| 接口请求 | Requests + Session + Retry |
| UI 自动化 | Playwright + Page Object |
| 报告 | pytest-html |
| 日志 | logging（控制台 + 文件） |
| 重试 | urllib3 Retry（接口）、pytest-rerunfailures（UI） |
| CI/CD | GitHub Actions |
| 版本管理 | Git + GitHub |

## 项目结构

api-auto-demo/
├── .github/workflows/test.yml      # GitHub Actions CI 配置
├── config/
│   └── config.py                   # BASE_URL、TIMEOUT
├── api/
│   ├── posts_api.py                # 文章接口封装
│   └── users_api.py                # 用户接口封装
├── ui/
│   └── pages/
│       ├── base_page.py            # 公共页面操作
│       ├── login_page.py           # 登录页
│       ├── inventory_page.py       # 商品列表页
│       └── cart_page.py            # 购物车页
├── data/
│   └── posts_data.py               # 参数化测试数据
├── testcases/
│   ├── test_posts.py               # 接口正常用例
│   ├── test_posts_exception.py     # 接口异常用例
│   ├── test_param.py               # 参数化用例
│   ├── test_users.py               # 用户接口用例
│   ├── test_fixture.py             # fixture 用例
│   └── ui/
│       ├── conftest.py             # UI fixture（browser/page）
│       ├── test_login_ui.py        # UI 登录用例
│       └── test_inventory_ui.py    # UI 购物车用例
├── utils/
│   ├── request_util.py             # 统一请求入口 + 重试
│   ├── logger.py                   # 日志模块
│   └── assert_util.py              # 断言封装
├── conftest.py                     # 全局 fixture
├── pytest.ini                      # pytest 配置
├── requirements.txt                # 依赖清单
└── README.md

## 框架设计说明

- 配置层：环境地址、超时时间集中管理，切换环境只改一处
- 接口封装层：每个接口一个函数，用例不关心请求细节
- 页面对象层：Page Object 模式，BasePage 放公共操作，页面类封装元素定位与业务动作，页面改版只改页面类
- 用例层：只写“调用 + 断言”，按正常、异常、参数化分类
- 公共层：fixture 管理 Session 复用、测试数据准备与清理
- 工具层：统一请求入口、日志记录、断言封装、重试机制
- 数据层：测试数据与代码分离，改数据不动用例
- CI 层：push 自动触发全量测试并上传报告

## 核心特性

### 接口自动化
- 封装 7 个接口函数（文章增删改查 + 用户查询）
- 20+ 条用例：正常路径、异常路径、参数化数据驱动
- pytest.mark.parametrize 实现一份代码跑多组数据
- fixture 管理 Session 复用与数据准备/清理
- 统一请求入口：5xx 重试 + 网络异常捕获 + 日志记录

### UI 自动化
- Playwright + Page Object 模式
- BasePage 公共操作，3 个页面类，7 条用例
- 覆盖登录成功/失败/空值/锁定用户、商品列表、加购物车、购物车校验
- 使用 expect(...).to_have_count() / to_have_text() 自动重试断言，消除异步渲染竞态
- 独立 context 数据隔离

### 工程化
- 日志：控制台 + logs/test.log，带时间戳和级别
- 报告：pytest-html 自动生成 report.html
- 重试：接口 5xx 重试，UI 用例 --reruns 1
- CI：GitHub Actions，push 自动跑全量，报告作为 artifact 上传

## 运行方式

pip install -r requirements.txt

playwright install chromium

pytest

pytest testcases --ignore=testcases/ui

pytest testcases/ui -v

运行后自动生成 report.html 测试报告，日志输出到 logs/test.log。

## 测试覆盖

- 接口：文章、用户两类接口，20+ 条用例，含正常、异常、参数化
- UI：登录、商品列表、购物车核心链路，7 条用例
- 全量 32 条用例

## 持续集成

集成 GitHub Actions，每次 push 到 main 分支自动执行全量测试，测试报告作为 artifact 上传。

## 说明

- 接口测试使用公开模拟接口 jsonplaceholder.typicode.com，其 POST/PUT/DELETE 为模拟写入，不持久化，因此 fixture 中采用已知存在的 id 做数据准备
- UI 测试使用公开练习站点 saucedemo.com