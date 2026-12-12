# ErisPulse-StorageDriverTemplate 开发事项

你必须遵守以下规则：

## 协议与兼容
- 1. 驱动经入口点组 `erispulse.driver.storage` 注册，值为包模块；模块导入时调用 `register_storage_backend` 完成自注册
- 2. 注册名 = 方言名 = `dialect.name` = 配置 `storage.backend` 取值，四处一致
- 3. 驱动是 I/O 实现后端，不是业务能力；scope/ownership/governance/lifecycle 语义不可替换，业务能力写模块
- 4. 接口与 SQLite/MySQL/PostgreSQL 驱动一致，切换后端零业务代码改动；已发布配置键不得改名或改语义
- 5. 声明 `ErisPulse>=x,<3` 兼容区间；数据库客户端依赖随包显式声明；`Storage` 类须声明类属性 `min_sdk_version`，与依赖下限一致

## 代码与测试
- 6. 公共方法完整 docstring（:param/:return/:raises）与类型标注；注释只写客观事实，不写设计缘由与历史叙事
- 7. 结构固定：`ConfigClass`（BaseConfig）+ `I18nClass`（BaseI18n）+ `Dialect`（SQLDialect）+ `Storage`（SQLStorageBase）+ `register()`
- 8. 配置字段默认值/描述/控件由 `ConfigClass` 声明，i18n 键路径 `core.storage.cfg.<注册名>.*`，不硬编码文案
- 9. 故障软降级：连接失败不阻塞、不崩溃框架；重试耗尽进入冷却，冷却结束自动试探
- 10. 修 bug 先有红测试；测试离线运行，禁止真实数据库连接、真实网络请求与读取用户 config；异常路径与正常路径同等对待
- 11. 真机验证脚本入 `tests/manual/`，conftest `collect_ignore` 排除
- 12. 用法示例只走 `sdk.storage`，不展示直接 import 后端类

## 文档与发布
- 13. 用户可感知变更更新 CHANGELOG.md（净差异，不记过程）；版本号三处一致：pyproject.toml、包内 `__version__`、CHANGELOG
- 14. README 分语言（英 README.md + 中 README.zh-CN.md + 繁中/日/俄），简洁事实式；发布走 GitHub Release 触发 PyPI

## 提交信息
- 15. 一行主题：Conventional Commits 类型前缀 + 中文概述；禁括号副标题、禁过程状态注记；细节归 CHANGELOG