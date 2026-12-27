# Angie-Plus

个人测试开发（SDET）练习仓库，用于沉淀 pytest 实践、接口自动化框架、Postman 接口练习和脱敏测试小工具。

> 本仓库只使用公开演示接口和虚构数据，不包含公司系统、内部接口、真实业务数据、账号或 Token。

## 技术栈

- Python 3.13（Python 3.10+ 可运行）
- pytest
- requests
- Postman
- CSV 标准库数据驱动
- Git / GitHub

## 目录结构

```text
Angie-Plus/
├── common/
│   └── api_client.py          # 接口请求封装
├── config/
│   └── settings.py            # 接口地址等配置
├── data/
│   └── sample_cases.csv       # CSV 测试数据
├── postman/                   # Postman 集合和环境导出，完成练习后补充
├── tests/
│   ├── conftest.py            # 公共 fixture
│   ├── test_smoke.py          # 冒烟、fixture、参数化示例
│   ├── test_data_driven.py    # CSV 数据驱动用例
│   └── test_api_client.py     # 接口封装层用例
├── requirements.txt
└── README.md
```

## 环境准备

Windows PowerShell：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 运行测试

在项目根目录执行：

```powershell
python -m pytest -v
```

只运行接口封装层用例：

```powershell
python -m pytest tests/test_api_client.py -v
```

接口用例会访问 JSONPlaceholder 公开演示接口；网络不可用时，接口用例可能失败，不影响本地纯逻辑用例。

## 当前练习内容

### 1. pytest 基础与 fixture

- `tests/conftest.py` 提供会话级 `project_root` 和函数级 `sample_payload`。
- `tests/test_smoke.py` 覆盖基础断言、fixture 注入和内联参数化。

### 2. CSV 数据驱动

- 数据文件：`data/sample_cases.csv`
- 测试文件：`tests/test_data_driven.py`
- 使用标准库 `csv.DictReader` 读取数据，再通过 `pytest.mark.parametrize` 展开用例。

### 3. 接口封装层雏形

当前分层：

- `config/settings.py`：保存公开接口地址。
- `common/api_client.py`：封装 `UserClient.get_user(user_id)`，统一处理请求、超时和状态码。
- `tests/test_api_client.py`：只调用封装方法并断言响应。

调用示例：

```python
from common.api_client import UserClient

client = UserClient()
user = client.get_user(1)
```

### 4. Postman 接口练习

练习使用 JSONPlaceholder 公开演示接口，环境变量为 `baseUrl`：

```text
https://jsonplaceholder.typicode.com
```

请求链：

1. `GET {{baseUrl}}/users/1`
   - After response 中提取用户 `id`：

     ```javascript
     pm.environment.set("userId", pm.response.json().id);
     ```

2. `GET {{baseUrl}}/posts?userId={{userId}}`
   - 断言状态码为 200、返回 10 条帖子，并且每条帖子的 `userId` 都等于 1。

完成后导出以下文件到 `postman/` 目录：

- `demo-api.postman_collection.json`
- `local-demo.postman_environment.json`

导入 Postman 时同时选择 `local-demo` 环境。环境文件只能保留公开 `baseUrl`，不能保存工作项目地址、账号、Token 或真实业务数据。

## 常用命令

```powershell
# 运行全部用例
python -m pytest -v

# 只运行 CSV 数据驱动用例
python -m pytest tests/test_data_driven.py -v

# 查看改动
git status

# 提交并推送
git add .
git commit -m "docs: improve readme and postman practice"
git push origin main
```

## 脱敏要求

- 不提交公司项目名、系统名、内部域名、接口路径、字段名、测试数据、账号、密码或 Token。
- 不提交 `.venv/`、`.idea/`、`__pycache__/`、`.pytest_cache/`。
- 外部接口练习统一使用 JSONPlaceholder 等公开演示服务。
