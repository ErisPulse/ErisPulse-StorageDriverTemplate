[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-StorageDriverTemplate" />

# ErisPulse-StorageDriverTemplate

**ErisPulse storage driver template — install to register, configure to enable.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Scaffold for an [ErisPulse](https://github.com/ErisPulse/ErisPulse) storage driver. Declare the package under the `erispulse.driver.storage` entry-point group; the framework discovers it, the module self-registers on import, and `storage.backend` switches `sdk.storage` to your backend with zero business-code change.

Ships with the four-part declaration skeleton, offline unit tests and a lint + test + build gate.

## Use this template

Create your repository from this template, then keep four names identical:

| Place | Template value | Change to |
|---|---|---|
| Package dir / `pyproject.toml` `name` | `erispulse_storage_template` / `ErisPulse-StorageDriverTemplate` | your package name |
| `TemplateDialect.name` | `template` | registration name (e.g. `mydb`) |
| entry-point key | `template` | same registration name |
| i18n key path | `core.storage.cfg.template.*` | `core.storage.cfg.<name>.*` |

The registration name is also the config section name: `ErisPulse.storage.<name>`.

Alternatively, `epsdk create driver -n MyStorage --driver-category storage` generates the same skeleton directly (driver category is a second-level choice) — no need to clone this template.

## Structure

```
src/erispulse_storage_template/
├── __init__.py        # calls register() on import
└── driver.py          # ConfigClass + I18nClass + Dialect + Storage + register()
tests/
├── conftest.py
└── test_driver.py     # offline, no database connection
```

## The four declarations

| Declaration | Base | Role |
|---|---|---|
| `ConfigClass` | `BaseConfig` (dataclass) | fields are config items; defaults, descriptions and widgets declared here |
| `I18nClass` | `BaseI18n` | translation keys, auto-registered under `core.storage.cfg.<name>.*` |
| `dialect` | `SQLDialect` | registration name, driver import name, placeholder style, column types, UPSERT |
| `Storage` | `SQLStorageBase` | connection pool and statement execution funnel |

Replace `driver_module` with your database client's import name and implement the seven connection/execution hooks. The official [MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) and [PostgreSQL](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) drivers are complete references.

## Declare dependencies

The database client dependency ships with your package; the framework never installs dependencies at runtime.

```toml
[project]
dependencies = [
    "ErisPulse>=x.y.z,<3",
    "your-db-client>=x.y.z",
]

[project.entry-points."erispulse.driver.storage"]
mydb = "erispulse_storage_mydb"
```

## Install and enable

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

Omitted config items fall back to the defaults declared in `ConfigClass`.

## Verify and use

```python
from ErisPulse.Core.storage import get_registered_backends

print(get_registered_backends())   # contains 'mydb' once registered
```

Business code always goes through the facade — never import the backend class:

```python
from ErisPulse import sdk

await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Checks

```bash
ruff check .
pytest -q
python -m build
```

Unit tests stay offline: no real database connection, no network, no reading user config. Real-machine verification scripts belong in `tests/manual/`.

Development rules: [AGENTS.md](AGENTS.md). Full guide: framework `docs/zh-CN/developer-guide/drivers/`.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [CliTemplate](https://github.com/ErisPulse/ErisPulse-CliTemplate) · [Documentation](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate/issues)

</div>