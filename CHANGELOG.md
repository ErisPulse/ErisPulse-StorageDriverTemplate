# 更新日志

记录发布状态之间的净差异，不记录开发过程。

## 0.1.0

- 存储驱动脚手架：`ConfigClass` + `I18nClass` + `Dialect` + `Storage` 四件套与 `register()`，经 entry-points 组 `erispulse.driver.storage` 装包即注册
- 配置字段翻译键覆盖五语言（zh-CN / zh-TW / en / ja / ru），键路径 `core.storage.cfg.template.*`
- 声明 `ErisPulse>=2.13.0.dev0,<3` 兼容区间；数据库客户端依赖随包声明
- 离线单元测试（不连数据库）与 lint + test + build 门禁
- `TemplateStorage` 类属性声明 `min_sdk_version="2.13.0.dev0"`；CI lint job 内含 MIN_SDK 声明检查 step