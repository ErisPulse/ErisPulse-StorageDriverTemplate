"""存储驱动骨架：ConfigClass + I18nClass + Dialect + Storage + 注册。

结构与官方 mysql/postgres 驱动一致，开发者按注释替换方言与执行细节即可。
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import ClassVar

from ErisPulse.Core.Bases.config_schema import BaseConfig
from ErisPulse.Core.Bases.i18n_schema import BaseI18n, I18nKey
from ErisPulse.Core.Bases.sql_base import SQLDialect, SQLStorageBase
from ErisPulse.Core.storage import register_storage_backend


class TemplateI18nKeys(BaseI18n):
    """配置字段翻译键声明（注册时自动登记，键路径 core.storage.cfg.template.*）。"""

    host: I18nKey = I18nKey(
        default="Host", zh_CN="主机", zh_TW="主機", en="Host", ja="ホスト", ru="Хост"
    )
    port: I18nKey = I18nKey(
        default="Port", zh_CN="端口", zh_TW="連接埠", en="Port", ja="ポート", ru="Порт"
    )
    database: I18nKey = I18nKey(
        default="Database", zh_CN="数据库", zh_TW="資料庫", en="Database", ja="データベース", ru="База данных"
    )


@dataclass
class TemplateConfig(BaseConfig):
    """后端配置声明：字段默认值/描述/控件由框架据此生成配置模板与面板表单。"""

    _schema_meta: ClassVar[dict] = {"title": "Template Storage"}

    host: str = field(
        default="127.0.0.1",
        metadata={
            "description": {"i18n": "core.storage.cfg.template.host", "default": "Host"},
            "required": False,
            "ui": {"widget": "text", "group": "connection", "order": 1},
        },
    )
    port: int = field(
        default=5432,
        metadata={
            "description": {"i18n": "core.storage.cfg.template.port", "default": "Port"},
            "required": False,
            "ui": {"widget": "number", "group": "connection", "order": 2},
        },
    )
    database: str = field(
        default="erispulse",
        metadata={
            "description": {"i18n": "core.storage.cfg.template.database", "default": "Database"},
            "required": False,
            "ui": {"widget": "text", "group": "basic", "order": 3},
        },
    )


class TemplateDialect(SQLDialect):
    """方言声明：注册名、驱动导入名、参数占位风格、列类型。"""

    name = "template"
    extra_name = "template"
    driver_module = "your_db_driver"  # 平台驱动导入名，缺失时框架报错并附安装指引
    key_column_type = "VARCHAR(255)"
    value_column_type = "TEXT"

    def translate_sql(self, sql: str) -> str:
        """将通用 ``?`` 占位符转换为平台参数风格。

        :param sql: [str] 通用 SQL。
        :return: [str] 平台方言 SQL。
        """
        return sql  # TODO: 按平台参数占位替换（如 %s / $1..$n）


class TemplateStorage(SQLStorageBase):
    """存储实现：继承 SQLStorageBase，声明 ConfigClass/I18nClass/dialect。

    连接池创建、语句执行、事务等平台相关方法按后端实现（参照官方 mysql/postgres 驱动）。
    """

    ConfigClass = TemplateConfig
    I18nClass = TemplateI18nKeys
    dialect = TemplateDialect()
    min_sdk_version = "2.13.0.dev0"


def register() -> None:
    """向框架注册本驱动（注册名 = 方言名，须与 dialect.name 一致）。"""
    register_storage_backend(TemplateDialect.name, TemplateStorage)
