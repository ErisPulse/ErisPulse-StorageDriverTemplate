[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-StorageDriverTemplate" />

# ErisPulse-StorageDriverTemplate

**Шаблон драйвера хранилища ErisPulse — установка регистрирует, настройка включает.**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

Каркас драйвера хранилища [ErisPulse](https://github.com/ErisPulse/ErisPulse). Объявите пакет в группе entry-points `erispulse.driver.storage` — фреймворк обнаружит его, модуль саморегистрируется при импорте, а переключение `storage.backend` делает `sdk.storage` вашим бэкендом без изменений в бизнес-коде.

В комплекте: каркас из четырёх объявлений, офлайн-тесты и гейт lint + test + build.

## Использование шаблона

Создайте репозиторий из этого шаблона и согласуйте четыре имени:

| Место | Значение в шаблоне | Заменить на |
|---|---|---|
| Каталог пакета / `name` в `pyproject.toml` | `erispulse_storage_template` / `ErisPulse-StorageDriverTemplate` | имя вашего пакета |
| `TemplateDialect.name` | `template` | имя регистрации (напр. `mydb`) |
| Ключ entry-point | `template` | то же имя регистрации |
| Путь ключей i18n | `core.storage.cfg.template.*` | `core.storage.cfg.<имя>.*` |

Имя регистрации — это также имя секции настроек: `ErisPulse.storage.<имя>`.

Аналогичный каркас можно создать напрямую командой `epsdk create driver -n MyStorage --driver-category storage` (категория драйвера — выбор второго уровня) — клонировать шаблон не нужно.

## Структура

```
src/erispulse_storage_template/
├── __init__.py        # вызывает register() при импорте
└── driver.py          # ConfigClass + I18nClass + Dialect + Storage + register()
tests/
├── conftest.py
└── test_driver.py     # офлайн, без подключения к БД
```

## Четыре объявления

| Объявление | База | Роль |
|---|---|---|
| `ConfigClass` | `BaseConfig` (dataclass) | поля — это параметры настроек; здесь объявляются значения по умолчанию, описания и виджеты |
| `I18nClass` | `BaseI18n` | ключи перевода, автоматически регистрируются в `core.storage.cfg.<имя>.*` |
| `dialect` | `SQLDialect` | имя регистрации, имя импорта драйвера, стиль плейсхолдеров, типы колонок, UPSERT |
| `Storage` | `SQLStorageBase` | пул соединений и воронка выполнения запросов |

Замените `driver_module` на имя импорта вашего клиента БД и реализуйте семь хуков соединения/выполнения. Полные образцы — официальные драйверы [MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) и [PostgreSQL](https://github.com/ErisPulse/ErisPulse-Storage-Postgres).

## Объявление зависимостей

Зависимость клиента БД поставляется с вашим пакетом; фреймворк не устанавливает зависимости во время выполнения.

```toml
[project]
dependencies = [
    "ErisPulse>=x.y.z,<3",
    "your-db-client>=x.y.z",
]

[project.entry-points."erispulse.driver.storage"]
mydb = "erispulse_storage_mydb"
```

## Установка и включение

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

Пропущенные параметры берут значения по умолчанию из `ConfigClass`.

## Проверка и использование

```python
from ErisPulse.Core.storage import get_registered_backends

print(get_registered_backends())   # содержит 'mydb' после регистрации
```

Бизнес-код всегда работает через фасад — не импортируйте класс бэкенда:

```python
from ErisPulse import sdk

await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## Проверки

```bash
ruff check .
pytest -q
python -m build
```

Тесты строго офлайн: без реальных подключений к БД, без сети, без чтения пользовательского config. Скрипты проверки на реальной машине — в `tests/manual/`.

Правила разработки: [AGENTS.md](AGENTS.md). Полное руководство: `docs/zh-CN/developer-guide/drivers/` во фреймворке.

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [CliTemplate](https://github.com/ErisPulse/ErisPulse-CliTemplate) · [Документация](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate/issues)

</div>