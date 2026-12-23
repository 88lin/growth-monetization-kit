# 增长营销案例库（Growth Case Library）

面向开发者与内容矩阵运营（GitHub、抖音、小红书、公众号）的原创中文增长案例库。素材来自 GrowthHackers 与 Marketing Examples 的**公开页面**，复盘内容为原创中文概述，结构化表格可直接导入 Notion 或 Excel。

- 抓取日期：2026-12-23
- 案例总数：109 条（Marketing Examples 100 条 + GrowthHackers 9 条）
- 已完成原创复盘样稿：5 条（见 `samples/`）

## 目录结构

```
growth-case-library/
├── README.md                         # 本文件
├── data/
│   ├── cases.csv                      # 主索引表（UTF-8 BOM，Excel / Notion 可直接导入）
│   └── cases.md                       # Markdown 表格镜像（GitHub / Notion 粘贴可用）
├── templates/
│   └── case-review-template.md        # 案例复盘模板
├── samples/                          # 5 条已完成的中文复盘样稿
│   ├── 01-zero-click-social.md
│   ├── 02-ugly-ads.md
│   ├── 03-rows-homepage.md
│   ├── 04-swirl-referral.md
│   └── 05-taylordle-content.md
├── docs/
│   ├── compliance.md                  # 合规边界与检查清单
│   └── update-workflow.md             # 更新流程、字段说明、自动化下一步
├── sources/
│   └── sources-index.md               # 来源站点、收录范围与未纳入部分
└── scripts/
    └── build_index.py                 # 索引生成脚本（CSV + Markdown）
```

## 表格字段一览

| 字段 | 说明 |
|---|---|
| id | 案例编号（ME-xxx / GH-xxx） |
| source_site | 来源站点 |
| source_url | 原始页面链接（必填，可回溯） |
| original_title | 英文原标题（原样保留） |
| category | 内容分类（Social / Ads / Landing Page / Referral / Content / SEO / Sales / Brand / Retention 等） |
| channel | 发布或投放渠道 |
| brand_or_subject | 品牌或主体（无法确认则留空） |
| tactic_summary_zh | 一句话中文策略摘要 |
| evidence_status | 证据状态（列表级 / 已复盘 / 指南 / 播客） |
| captured_at | 抓取日期 |
| tags | 自定义标签 |
| notes | 备注与合规提示 |

## 如何导入 Notion

1. 新建 Notion 数据库（Table 视图）。
2. 导入 `data/cases.csv`，字段按上表映射；`source_url` 设为 URL 类型，`captured_at` 设为日期类型。
3. `data/cases.md` 可作为只读备份，或直接复制表格行粘贴到 Notion。

## 如何新增一条复盘

1. 在 `data/cases.csv` 选一条 `public-listing-only` 的案例。
2. 复制 `templates/case-review-template.md` 到 `samples/`，按模板填写原创中文复盘。
3. 在 `scripts/build_index.py` 的 `REVIEWED` 字典补充该案例信息，重新运行脚本生成索引。
4. 按 `docs/compliance.md` 清单自检后归档。

## 合规要点（摘要）

- 只引用公开信息与短摘录，每条附来源链接；不复制原文、图片、截图、邮件、视频脚本。
- 不转卖第三方付费课程、插件、模板或素材。
- 不编造收入、用户数、转化率等数据；来源页面披露的数字一律标注「未独立核验」。
- 需要登录/付费的社区内容不纳入；品牌名称仅作事实背景，不暗示授权或合作。

完整边界见 `docs/compliance.md`。

## 已覆盖的复盘视角（5 条样稿）

| ID | 分类 | 主题 | 可迁移场景 |
|---|---|---|---|
| ME-001 | Social | 信息流内闭环重发旧素材，减少外链跳转 | 抖音切片、小红书图文、公众号摘要 |
| ME-007 | Ads | 低成本多版本广告素材并行测试 | 短视频口播矩阵、落地页文案 A/B |
| ME-010 | Landing Page | 产品本体作为首页，前置上手体验 | 工具产品 Demo、GitHub README 示例 |
| ME-028 | Referral | 身份符号驱动的社群推荐循环 | 账号标签、话题标识、开源徽章群体 |
| ME-099 | Content | 粉丝文化热点互动小游戏反哺订阅 | 热点模板、小测验、可运行工具示例 |

## 下一步可自动化项

详见 `docs/update-workflow.md` 第三节：列表增量抓取、死链检查、Notion API 同步、标签归一、复盘质量校验、选题看板。
