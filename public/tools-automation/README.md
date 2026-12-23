# Tools Automation · 自动化 / AI 工作台工具评估与搭建文档

第三批六个公开工具：n8n、Dify、public-apis、free-for-dev、Ollama、Open WebUI。本目录完成本地可运行性、依赖、免费额度与最小落地路径评估，产出最小 AI 工作台搭建文档，并映射到前两批机会方向。与前两批目录（`growth-case-library/`、`opportunities/`）独立存放。

## 目录结构

```
tools-automation/
├── README.md                     # 本文件
├── data/
│   ├── tools.csv                 # 工具清单（UTF-8 BOM，可导入 Excel / Notion）
│   └── tools.md                  # 同内容 Markdown 镜像表
├── docs/
│   ├── setup-guide.md             # 逐工具前置条件、命令、目录结构、启动 / 停止 / 验证
│   ├── workbench-minimal.md       # 最小工作台分层架构与分阶段落地顺序
│   ├── opportunity-mapping.md    # 工具 → 机会方向映射表
│   └── （来源索引见 sources/）
├── sources/
│   └── sources-index.md          # 六个仓库来源、许可证与抓取合规说明
└── scripts/
    └── build_tools.py             # 生成 CSV / Markdown 双表
```

## 工具速览

| ID | 工具 | 定位 | 本机现状要点 |
|---|---|---|---|
| T-01 | n8n | 工作流自动化 / AI Agent 编排 | Docker 路径；本机 Docker 未安装；Node 22 可用待复核 |
| T-02 | Dify | LLM 应用 / RAG / Agent 平台 | 需 Docker Compose；最低 2 核 4 GiB RAM；本机 RAM 满足、Docker 缺失 |
| T-03 | public-apis | 公开 API 目录（无需安装） | 选型以 API 提供方条款为准 |
| T-04 | free-for-dev | 免费层服务目录（无需安装） | 原型阶段降本参考；免费条款可能变更 |
| T-05 | Ollama | 本地大模型运行时 | Linux 可装；受内存 / 磁盘 / 无 GPU 约束；模型许可单独核对 |
| T-06 | Open WebUI | 对话 Web 界面 | Python 3.12 路径可用；Docker 路径待环境补齐 |

## 最小落地路径（摘要）

1. **阶段 1**：Ollama + Open WebUI（非 Docker）跑通本地对话最小版本；
2. **阶段 2**：补齐运行条件后接入 n8n，沉淀可复用自动化流程；
3. **阶段 3**：需要知识库 / Agent 应用时再部署 Dify。

详细命令、目录结构与未验证事项见 `docs/setup-guide.md`；架构与阶段划分见 `docs/workbench-minimal.md`。

## 合规边界

- 只基于公开 README 与目录资料；不复制原文长段落、截图、品牌图片。
- 本机未启动服务，文档不虚构运行结果、不标注未实测的性能数据。
- 各工具许可证独立适用；模型权重许可逐条核对；API 与免费层服务以提供方官方条款为准。
- 不承诺收入；工具服务于 `opportunities/` 中已评估的方向，不改变其相对排序。

## 可自动化的后续项

- 环境前置条件脚本化：检测 Docker、Compose 版本、内存、磁盘、Python / Node 版本并输出清单。
- 工作台部署脚本：按阶段 1 → 2 → 3 生成目录结构与配置模板（凭证走环境变量，不入库）。
- 定期比对六个仓库 README 变化，更新 `data/tools.csv` 中的依赖与命令备注。
