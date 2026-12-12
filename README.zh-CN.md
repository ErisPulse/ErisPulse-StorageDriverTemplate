[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-StorageDriverTemplate" />

# ErisPulse-StorageDriverTemplate

**ErisPulse 存储驱动模板——装包即注册，改配置即启用。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 存储驱动的脚手架。在入口点组 `erispulse.driver.storage` 下声明本包，框架自动发现、模块导入即自注册，`storage.backend` 一改 `sdk.storage` 即为你的后端，业务代码零改动。

自带四件套声明骨架、离线单元测试与 lint + test + build 门禁。

## 使用模板

用本模板创建你的仓库，然后让四处名字保持一致：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 包目录 / `pyproject.toml` 的 `name` | `erispulse_storage_template` / `ErisPulse-StorageDriverTemplate` | 你的包名 |
| `TemplateDialect.name` | `template` | 注册名（如 `mydb`） |
| entry-point 键 | `template` | 同上注册名 |
| i18n 键路径 | `core.storage.cfg.template.*` | `core.storage.cfg.<注册名>.*` |

注册名同时是配置节名：`ErisPulse.storage.<注册名>`。

也可直接用 `epsdk create driver -n MyStorage --driver-category storage` 生成同类骨架（驱动类目为二级选择），无需克隆本模板。

## 结构

```
src/erispulse_storage_template/
├── __init__.py        # 导入即调用 register()
└── driver.py          # ConfigClass + I18nClass + Dialect + Storage + register()
tests/
├── conftest.py
└── test_driver.py     # 离线，不连数据库
```

## 四件套声明

| 声明 | 基类 | 作用 |
|---|---|---|
| `ConfigClass` | `BaseConfig`（dataclass） | 字段即配置项，默认值 / 描述 / 控件由此声明 |
| `I18nClass` | `BaseI18n` | 翻译键，注册时自动登记到 `core.storage.cfg.<注册名>.*` |
| `dialect` | `SQLDialect` | 注册名、驱动导入名、占位符风格、列类型、UPSERT |
| `Storage` | `SQLStorageBase` | 连接池与语句执行漏斗 |

把 `driver_module` 换成你的数据库客户端导入名，并实现七个连接 / 执行钩子。官方 [MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) 与 [PostgreSQL](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) 驱动是完整参照。

## 声明依赖

数据库客户端依赖随你的包安装，框架不在运行时安装任何依赖。

```toml
[project]
dependencies = [
    "ErisPulse>=x.y.z,<3",
    "your-db-client>=x.y.z",
]

[project.entry-points."erispulse.driver.storage"]
mydb = "erispulse_storage_mydb"
```

## 安装并启用

```bash
pip install -e .
```

```toml
[ErisPulse.storage]
backend = "mydb"

[ErisPulse.storage.mydb]
host = "127.0.0.1"
port = 5432
database = "erispulse"
```

没写的配置项取 `ConfigClass` 声明的默认值。

## 验证与使用

```python
from ErisPulse.Core.storage import get_registered_backends

print(get_registered_backends())   # 注册成功后含 'mydb'
```

业务代码一律走门面，不要 import 后端类：

```python
from ErisPulse import sdk

await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 检查

```bash
ruff check .
pytest -q
python -m build
```

单元测试保持离线：禁真实数据库连接、禁网络、禁读用户 config。真机验证脚本入 `tests/manual/`。

开发规则见 [AGENTS.md](AGENTS.md)。完整指南见框架 `docs/zh-CN/developer-guide/drivers/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [CliTemplate](https://github.com/ErisPulse/ErisPulse-CliTemplate) · [文档](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate/issues)

</div>