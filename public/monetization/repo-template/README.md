# 产品仓库骨架（待建 GitHub 仓库模板）

> 本目录是未来公开产品仓库的结构模板；正式仓库创建前，按 `../repo-structure.md` 补齐模块内容。

## 目录

| 目录 | 用途 |
|---|---|
| `docs/` | 服务范围、交付 SOP、定价方式说明 |
| `examples/` | 脱敏示例输入输出与演示流程（含 `csv-cleanup-demo/` 可运行示例） |
| `templates/` | 报价单、线索表单字段、外联话术、可复用脚本、提示词模板、交付检查清单 |
| `snippets/` | 常用代码片段（机会 A：接单外包） |
| `src/` | 核心功能代码（机会 B：小工具 / 模板） |
| `modules/`、`tutorials/`、`demos/`、`content/` | 开源模块、教程复盘、演示配置、待发布草稿（机会 C） |

## 已备齐的接单起步材料

- [报价单模板](templates/quote-template.md)：范围、里程碑付款、修改次数、交付归属、验收标准；
- [线索表单字段表](templates/lead-form-fields.csv)：可直接导入表格或表单工具，真实线索放私密仓库；
- [外联话术](templates/outreach-script.md)：私信 / 社群 / 平台简介版与跟进节奏，不夸大；
- [CSV 清洗示例](examples/csv-cleanup-demo/README.md)：可本地运行的脱敏演示，作为能力证明。

## 快速开始
1. 复制本骨架为正式仓库；
2. 按 `docs/service-scope.md` 明确服务边界；
3. 示例与模板放入 `examples/`、`templates/`；
4. 公开前确认许可证、第三方素材许可，并排除凭证与私有数据（见 `.gitignore`）。

## 许可与合规
- 许可证选择见 `LICENSE-NOTE.md`；
- 不复制第三方图片、截图、品牌素材；示例数据脱敏；
- 交付流程与验收标准见 `docs/delivery-sop.md`，定价口径见 `docs/pricing-note.md`。
