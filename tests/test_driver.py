"""存储驱动骨架离线单元测试（不连数据库）。"""

import importlib
from pathlib import Path

import erispulse_storage_template as tpl

try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

# ErisPulse.Core.storage 属性被单例遮蔽，取真实子模块须 importlib
storage_mod = importlib.import_module("ErisPulse.Core.storage")


def test_registered():
    assert "template" in storage_mod.get_registered_backends()


def test_dialect_name_matches_registration():
    assert tpl.TemplateDialect.name == "template"
    assert tpl.TemplateStorage.dialect.name == tpl.TemplateDialect.name


def test_storage_declarations():
    assert tpl.TemplateStorage.ConfigClass is tpl.TemplateConfig
    assert tpl.TemplateStorage.I18nClass is tpl.TemplateI18nKeys


def test_config_defaults():
    cfg = tpl.TemplateConfig()
    assert cfg.host == "127.0.0.1"
    assert cfg.port == 5432
    assert cfg.database == "erispulse"


def test_i18n_keys_cover_five_languages():
    for name in ("host", "port", "database"):
        key = getattr(tpl.TemplateI18nKeys, name)
        assert key.default
        for lang in ("zh-CN", "zh-TW", "en", "ja", "ru"):
            assert key.translations.get(lang), f"{name} 缺 {lang}"


def test_dialect_declares_driver_module():
    assert tpl.TemplateDialect.driver_module


def test_translate_sql_is_placeholder_passthrough():
    dialect = tpl.TemplateDialect()
    assert dialect.translate_sql("SELECT ?") == "SELECT ?"


def test_entry_point_declaration_resolves():
    root = Path(__file__).resolve().parents[1]
    with (root / "pyproject.toml").open("rb") as fh:
        data = tomllib.load(fh)
    eps = data["project"]["entry-points"]["erispulse.driver.storage"]
    assert eps["template"] == "erispulse_storage_template"
    assert importlib.import_module(eps["template"]) is tpl
