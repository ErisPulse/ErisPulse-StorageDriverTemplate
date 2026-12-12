[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-StorageDriverTemplate" />

# ErisPulse-StorageDriverTemplate

**ErisPulse 儲存驅動模板——安裝套件即註冊，改設定即啟用。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) 儲存驅動的腳手架。在入口點群組 `erispulse.driver.storage` 下宣告本套件，框架自動發現、模組匯入即自註冊，`storage.backend` 一改 `sdk.storage` 即為你的後端，業務程式碼零改動。

自帶四件套宣告骨架、離線單元測試與 lint + test + build 門禁。

## 使用模板

用本模板建立你的倉庫，然後讓四處名稱保持一致：

| 位置 | 模板值 | 改成 |
|---|---|---|
| 套件目錄 / `pyproject.toml` 的 `name` | `erispulse_storage_template` / `ErisPulse-StorageDriverTemplate` | 你的套件名 |
| `TemplateDialect.name` | `template` | 註冊名（如 `mydb`） |
| entry-point 鍵 | `template` | 同上註冊名 |
| i18n 鍵路徑 | `core.storage.cfg.template.*` | `core.storage.cfg.<註冊名>.*` |

註冊名同時是設定節名：`ErisPulse.storage.<註冊名>`。

也可直接用 `epsdk create driver -n MyStorage --driver-category storage` 產生同類骨架（驅動類目為二級選擇），無需複製本模板。

## 結構

```
src/erispulse_storage_template/
├── __init__.py        # 匯入即呼叫 register()
└── driver.py          # ConfigClass + I18nClass + Dialect + Storage + register()
tests/
├── conftest.py
└── test_driver.py     # 離線，不連資料庫
```

## 四件套宣告

| 宣告 | 基類 | 作用 |
|---|---|---|
| `ConfigClass` | `BaseConfig`（dataclass） | 欄位即設定項，預設值 / 描述 / 控件由此宣告 |
| `I18nClass` | `BaseI18n` | 翻譯鍵，註冊時自動登記到 `core.storage.cfg.<註冊名>.*` |
| `dialect` | `SQLDialect` | 註冊名、驅動匯入名、佔位符風格、列類型、UPSERT |
| `Storage` | `SQLStorageBase` | 連線池與語句執行漏斗 |

把 `driver_module` 換成你的資料庫客戶端匯入名，並實作七個連線 / 執行鉤子。官方 [MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) 與 [PostgreSQL](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) 驅動是完整參照。

## 宣告依賴

資料庫客戶端依賴隨你的套件安裝，框架不在執行期安裝任何依賴。

```toml
[project]
dependencies = [
    "ErisPulse>=x.y.z,<3",
    "your-db-client>=x.y.z",
]

[project.entry-points."erispulse.driver.storage"]
mydb = "erispulse_storage_mydb"
```

## 安裝並啟用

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

沒寫的設定項取 `ConfigClass` 宣告的預設值。

## 驗證與使用

```python
from ErisPulse.Core.storage import get_registered_backends

print(get_registered_backends())   # 註冊成功後含 'mydb'
```

業務程式碼一律走門面，不要 import 後端類：

```python
from ErisPulse import sdk

await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## 檢查

```bash
ruff check .
pytest -q
python -m build
```

單元測試保持離線：禁真實資料庫連線、禁網路、禁讀使用者 config。真機驗證腳本入 `tests/manual/`。

開發規則見 [AGENTS.md](AGENTS.md)。完整指南見框架 `docs/zh-CN/developer-guide/drivers/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [CliTemplate](https://github.com/ErisPulse/ErisPulse-CliTemplate) · [文件](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate/issues)

</div>