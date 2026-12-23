# 更新流程（update-workflow）

## 一、日常更新步骤（人工可执行）

### 第 1 步：采集公开列表

1. 打开来源站点首页：
   - https://marketingexamples.com/
   - https://intl.growthhackers.com/guides
   - https://podcast.growthhackers.com/podcast
2. 运行 `scripts/build_index.py` 前，把新增链接与标题追加到脚本中的 `ME` / `GH` 列表。
3. 执行：

```bash
cd growth-case-library
python3 scripts/build_index.py
```

脚本会重新生成 `data/cases.csv` 与 `data/cases.md`，保持 ID 顺序与已有行不被覆盖。

### 第 2 步：选题与复盘

1. 在 `data/cases.csv` 中挑选待复盘案例，优先选择分类覆盖不同漏斗位置（获取、激活、留存、推荐、变现）。
2. 复制 `templates/case-review-template.md`，在 `samples/` 下新建复盘文件。
3. 只阅读公开详情页，按模板填写背景、做法、机制、迁移点、证据边界。
4. 在 `build_index.py` 的 `REVIEWED` 字典中补充该案例的渠道、主体、中文摘要与证据状态，重新生成索引。

### 第 3 步：合规自检

对照 `docs/compliance.md` 第 5 节清单逐项检查；确认无原文复制、无图片转存、无编造数字后再归档。

### 第 4 步：归档与索引同步

- 复盘文件命名：`samples/<ID>-<分类>-<短标题>.md`
- CSV 与 Markdown 索引由脚本统一生成，不要手工编辑 `data/` 下的表格文件。
- 新增标签时在 CSV `tags` 列填写，多个标签用分号分隔。

## 二、字段说明（CSV / Notion 导入）

| 字段 | 含义 | 填写规则 |
|---|---|---|
| id | 案例编号 | ME-xxx = Marketing Examples；GH-xxx = GrowthHackers，脚本自动生成 |
| source_site | 来源站点 | 固定枚举值 |
| source_url | 原始页面链接 | 必填，不可留空 |
| original_title | 英文原标题 | 原样保留，不翻译 |
| category | 内容分类 | 来自 URL 路径或站点栏目 |
| channel | 投放/发布渠道 | 复盘后补充 |
| brand_or_subject | 品牌或主体 | 无法确认则留空，不猜测 |
| tactic_summary_zh | 中文策略摘要 | 原创一句话概述 |
| evidence_status | 证据状态 | public-listing-only / public-detail-reviewed / public-guide / public-podcast |
| captured_at | 抓取日期 | YYYY-MM-DD |
| tags | 自定义标签 | 分号分隔 |
| notes | 备注与合规提示 | 自动生成，可补充核验记录 |

## 三、可自动化的下一步（建议优先级）

1. **列表增量抓取**：脚本定时解析首页 HTML，提取新链接并与 `data/cases.csv` 比对，只追加新增行，避免手工维护列表。
2. **死链检查**：定期请求 `source_url`，记录 404 / 改版 / 跳转，在备注中标注失效。
3. **Notion 同步**：CSV 导入 Notion 数据库后，可用 Notion API 按 `id` 增量更新字段；字段映射见上表。
4. **分类与标签归一**：把同义渠道名（如 Twitter / X、Landing Page / LP）映射到统一标签。
5. **复盘质量校验**：脚本检查每条 sample 是否包含来源链接、证据状态与「未核验信息」小节。
6. **选题看板**：按漏斗位置、分类、证据状态生成待复盘队列，供内容矩阵选题使用。

## 四、频率建议

- 列表采集：每周一次即可，案例站点更新频率不高。
- 复盘节奏：每周 2–5 条，先覆盖 Social、Ads、Landing Page、Referral、Content、SEO、Retention、Sales、Brand 各分类。
- 合规复核：每批次归档前一次；对外发布前再复核一次。
