# 仓库结构（现有项目目录 + 待建 GitHub 仓库模块）

## 1. 当前主项目目录（本地交付物）

```
project-root/
├── README.md                       # 最终总览：拆分规则 → 赚钱机会 → 7 天计划 → 仓库结构 → 合规边界
├── scripts/validate_repo.py        # 本地与 Actions 共用校验脚本（CSV / Markdown / 占位规则）
├── .github/workflows/validate.yml  # 公开仓库运行的最小校验工作流
├── public/                          # 可公开内容
│   ├── monetization/                # 变现导向最终方案（本目录）
│   │   ├── opportunities.md         # 3 个机会：MVP / 定价 / 入口 / 交付 / 收款 / 仓库模块
│   │   ├── 7-day-plan.md            # 每日可验证产出表
│   │   ├── tools-decision.md        # 工具现在搭建 / 暂缓决策
│   │   ├── repo-structure.md        # 本文件
│   │   └── data/monetization.csv    # 三机会摘要表（可导入 Excel / Notion）
│   ├── growth-case-library/        # 第一批：营销案例库（支撑营销选题与复盘模板）
│   ├── opportunities/              # 第二批：机会评分、排序与来源索引（支撑材料）
│   └── tools-automation/            # 第三批：工具评估、搭建文档与机会映射（支撑材料）
└── private/                        # 私密资料预留：占位 README + .env.example，无真实数据，不推送公开仓库
```

## 2. 待建 GitHub 仓库：统一基础结构

三个机会可共用一个主仓库，也可按机会拆分为独立仓库；公共模块保持一致：

```
repo/
├── README.md                  # 项目定位、示例、快速开始、服务 / 产品入口、联系方式
├── LICENSE                    # 开源许可证；商业交付与开源贡献边界写清
├── CHANGELOG.md               # 版本与功能更新记录
├── docs/
│   ├── service-scope.md        # 服务边界、不承接的需求
│   ├── delivery-sop.md         # 交付流程、验收清单、合规备注
│   └── pricing-note.md         # 定价方式与范围说明（不含收入承诺）
├── examples/                  # 脱敏示例输入输出与演示流程
├── templates/                 # 可复用脚本、配置、提示词与流程模板
└── .github/                   # Issue 模板、协作说明（按需）
```

## 3. 各机会专属模块

### 机会 A · 接单外包
- `snippets/`：常用代码片段；
- `examples/`：脱敏交付示例；
- `docs/delivery-sop.md`：需求确认 → 里程碑 → 验收 → 维护约定。

### 机会 B · 小工具 / 模板
- `src/` 或 `app/`：核心功能；
- `scripts/`：辅助脚本；
- `docs/install.md`、`docs/limitations.md`：安装配置、限制与数据合规说明。

### 机会 C · 开源 + 内容矩阵
- `modules/`：开源功能模块；
- `tutorials/`：教程与复盘 Markdown（对应短视频 / 图文脚本）；
- `demos/`：演示配置与脱敏示例；
- `content/`：待发布内容草稿（不提交未授权素材与私有凭证）。

## 4. 目录与凭证约定

- 凭证、API Key、客户私有数据不进入仓库；使用本地环境变量或不入库的配置文件管理。
- 示例数据必须脱敏；第三方素材使用前确认许可，不复制图片、截图与品牌资产。
- 仓库公开前对照 `7-day-plan.md` 的发布检查清单与 `../growth-case-library/docs/compliance.md` 的口径。

## 5. 支撑材料到机会的引用关系

| 支撑目录 | 用途 | 对应机会 |
|---|---|---|
| `public/growth-case-library/` | 营销案例分类、复盘模板、内容选题参考 | B、C |
| `public/opportunities/` | 四维评分、机会排序、来源仓库与合规排除清单 | A、B、C |
| `public/tools-automation/` | 工具可运行性、搭建命令、机会映射与暂缓决策 | A、B、C |
| `private/` | 后续私密线索、报价、合同备注与私有配置预留 | A、C |
