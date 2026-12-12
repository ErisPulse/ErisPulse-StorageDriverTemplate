[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Русский](README.ru.md)

<div align="center">

<img src="https://raw.githubusercontent.com/ErisPulse/ErisPulse/main/.github/assets/ErisPulseLogo.png" width="180" alt="ErisPulse-StorageDriverTemplate" />

# ErisPulse-StorageDriverTemplate

**ErisPulse ストレージドライバテンプレート — インストールで登録、設定で有効化。**

<p>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License"></a>
  <img src="https://raw.githubusercontent.com/ErisPulse/.github/main/assets/badges/official.svg" alt="ErisPulse Official">
</p>

</div>

---

[ErisPulse](https://github.com/ErisPulse/ErisPulse) ストレージドライバのスキャフォールド。エントリポイントグループ `erispulse.driver.storage` に本パッケージを宣言すると、フレームワークが自動検出し、モジュールは import 時に自己登録する。`storage.backend` を切り替えるだけで `sdk.storage` があなたのバックエンドになり、ビジネスコードは無変更。

4 点セットの宣言スケルトン、オフライン単体テスト、lint + test + build ゲートを同梱。

## テンプレートを使う

本テンプレートからリポジトリを作成し、4 か所の名前を一致させる：

| 箇所 | テンプレート値 | 変更先 |
|---|---|---|
| パッケージディレクトリ / `pyproject.toml` の `name` | `erispulse_storage_template` / `ErisPulse-StorageDriverTemplate` | 自分のパッケージ名 |
| `TemplateDialect.name` | `template` | 登録名（例 `mydb`） |
| entry-point のキー | `template` | 同じ登録名 |
| i18n キーパス | `core.storage.cfg.template.*` | `core.storage.cfg.<登録名>.*` |

登録名は設定セクション名でもある：`ErisPulse.storage.<登録名>`。

`epsdk create driver -n MyStorage --driver-category storage` で同等のスケルトンを直接生成することもできます（ドライバカテゴリは第 2 レベルの選択。このテンプレートのクローンは不要）。

## 構成

```
src/erispulse_storage_template/
├── __init__.py        # import 時に register() を呼ぶ
└── driver.py          # ConfigClass + I18nClass + Dialect + Storage + register()
tests/
├── conftest.py
└── test_driver.py     # オフライン、DB 接続なし
```

## 4 点セットの宣言

| 宣言 | 基底 | 役割 |
|---|---|---|
| `ConfigClass` | `BaseConfig`（dataclass） | フィールドが設定項目。既定値・説明・ウィジェットをここで宣言 |
| `I18nClass` | `BaseI18n` | 翻訳キー。登録時に `core.storage.cfg.<登録名>.*` へ自動登記 |
| `dialect` | `SQLDialect` | 登録名、ドライバ import 名、プレースホルダ様式、列型、UPSERT |
| `Storage` | `SQLStorageBase` | コネクションプールと文実行ファンネル |

`driver_module` を自分の DB クライアントの import 名に替え、7 つの接続／実行フックを実装する。公式 [MySQL](https://github.com/ErisPulse/ErisPulse-Storage-MySQL) と [PostgreSQL](https://github.com/ErisPulse/ErisPulse-Storage-Postgres) ドライバが完全な参照実装。

## 依存を宣言

DB クライアント依存は自分のパッケージに同梱する。フレームワークは実行時に依存をインストールしない。

```toml
[project]
dependencies = [
    "ErisPulse>=x.y.z,<3",
    "your-db-client>=x.y.z",
]

[project.entry-points."erispulse.driver.storage"]
mydb = "erispulse_storage_mydb"
```

## インストールと有効化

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

省略した設定項目は `ConfigClass` が宣言した既定値を取る。

## 確認と使用

```python
from ErisPulse.Core.storage import get_registered_backends

print(get_registered_backends())   # 登録成功なら 'mydb' を含む
```

ビジネスコードは常にファサード経由。バックエンドクラスを import しない：

```python
from ErisPulse import sdk

await sdk.storage.aset("greeting", {"hello": "world"})
value = await sdk.storage.aget("greeting")
```

## チェック

```bash
ruff check .
pytest -q
python -m build
```

単体テストはオフライン厳守：実 DB 接続・ネットワーク・ユーザ config 読み取りは禁止。実機検証スクリプトは `tests/manual/` に置く。

開発ルールは [AGENTS.md](AGENTS.md)。完全なガイドはフレームワーク `docs/zh-CN/developer-guide/drivers/`。

---

<div align="center">

**Related** · [ErisPulse](https://github.com/ErisPulse/ErisPulse) · [CliTemplate](https://github.com/ErisPulse/ErisPulse-CliTemplate) · [ドキュメント](https://www.erisdev.com) · [Issues](https://github.com/ErisPulse/ErisPulse-StorageDriverTemplate/issues)

</div>