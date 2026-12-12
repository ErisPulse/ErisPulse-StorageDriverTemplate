"""ErisPulse 存储驱动模板包。

导入即注册：框架经 entry-points 组 ``erispulse.driver.storage`` 加载本模块，
模块内调用 ``register_storage_backend`` 完成自注册。
"""

from .driver import TemplateConfig, TemplateDialect, TemplateI18nKeys, TemplateStorage
from .driver import register as _register

__version__ = "0.1.0"

_register()

__all__ = [
    "TemplateConfig",
    "TemplateDialect",
    "TemplateI18nKeys",
    "TemplateStorage",
    "__version__",
]
