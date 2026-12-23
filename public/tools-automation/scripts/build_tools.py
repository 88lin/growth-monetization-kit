# -*- coding: utf-8 -*-
"""Generate tools.csv and tools.md for the third-batch tool inventory.
Facts come from public READMEs only; no runtime results are claimed.
"""
import csv, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOOLS = [
("T-01", "n8n", "n8n-io/n8n", "https://github.com/n8n-io/n8n",
 "工作流自动化 / AI Agent 编排平台",
 "可自托管运行（Docker 或 Node 环境）",
 "Docker；或 Node.js 运行环境；默认本地 SQLite 存储，无需外部数据库",
 "fair-code（Sustainable Use License）；社区自托管免费，企业版付费",
 "自托管社区版本无按执行次数计费；云服务与企业功能另计",
 "Docker 单容器启动 → 浏览器打开画布 → 用模板或节点拼接一条自动化流程；详见 docs/setup-guide.md",
 "O-03 接单交付 AI 工作流；O-05 监控提醒自动化；O-08 企业流程自动化咨询；O-01 产品内部流程",
 "本机未安装 Docker；Node 22 可用；7.9 GiB RAM；磁盘空闲 9.7 GB",
 "README 列出 1500+ 集成与模板；许可证条款需在商用前阅读 LICENSE.md。"),
("T-02", "Dify", "langgenius/dify", "https://github.com/langgenius/dify",
 "LLM 应用 / RAG / Agent 搭建平台",
 "可自托管；官方路径为 Docker Compose",
 "Docker 守护进程 + Docker Compose v2.35.0+；至少 2 CPU 核、4 GiB RAM；OpenSSL",
 "基于 Apache 2.0 的 Dify 开源许可证（附加条件）；社区版免费，企业版付费",
 "社区版自托管免费；模型调用费用取决于所接模型 API 或本地模型",
 "克隆仓库 → docker 目录复制 .env → docker compose up -d → 浏览器完成初始化；本机当前无 Docker，前置条件见搭建文档",
 "O-01 垂类 AI 工具 / RAG 应用；O-08 面向客户的 AI 助手；O-02 开源作品集展示",
 "本机未安装 Docker；RAM 7.9 GiB 满足最低 4 GiB；磁盘 9.7 GB；需先具备 Docker Compose 环境",
 "README 明确最低资源要求；升级时保留既有 .env；企业版 SSO / 权限等功能不在社区版。"),
("T-03", "public-apis", "public-apis/public-apis", "https://github.com/public-apis/public-apis",
 "公开 REST API 目录（资源清单，非可运行服务）",
 "无需本地安装；浏览目录即可",
 "无运行时依赖；调用具体 API 时按其文档申请密钥",
 "目录为社区维护清单；各 API 的版权、许可与条款以提供方为准",
 "各 API 免费额度、限流、是否需要密钥差异很大，须逐条核实",
 "按分类检索可用 API → 阅读端点文档与条款 → 在最小原型中接入一个接口；不存储或转卖 API 数据",
 "O-01 微工具的外部数据 / 功能接入；O-04 公开数据整理与分发",
 "纯资料目录，与本机环境无关",
 "README 含赞助方 API 推广；选型时以 API 提供方官方条款为准，不把目录条目视为背书。"),
("T-04", "free-for-dev", "ripienaar/free-for-dev", "https://github.com/ripienaar/free-for-dev",
 "开发者免费额度服务目录（资源清单，非可运行服务）",
 "无需本地安装；浏览目录即可",
 "无运行时依赖；注册使用具体服务时遵守其免费层条款",
 "目录清单；所列服务各自的免费层协议与限制独立适用",
 "免费层多为额度 / 期限限制；部分服务免费层不保证长期可用；条款可能变更",
 "按基础设施、数据库、托管、分析等分类检索免费层服务 → 用于原型阶段降低现金成本；生产前复核额度与条款",
 "O-01 / O-02 原型阶段降低成本；O-03 接单项目的托管与工具选型参考",
 "纯资料目录，与本机环境无关",
 "清单只收录 as-a-Service 服务，不含自托管软件；免费层须为持续免费而非短期试用。"),
("T-05", "Ollama", "ollama/ollama", "https://github.com/ollama/ollama",
 "本地大模型运行时（开源）",
 "Linux 可通过官方安装脚本运行；模型在本机 RAM / 显存中加载",
 "Linux 主机；模型所需内存与磁盘随模型大小变化；对外提供 REST API（默认 11434）",
 "开源（MIT 许可证）；模型权重各自附带许可，需逐条查看",
 "运行时本身免费、无按 token 计费；模型下载占用磁盘；无 GPU 时 CPU 推理速度较慢",
 "安装脚本 → ollama pull 拉取小尺寸模型 → ollama run 对话 → 通过 REST API 被其他工具调用；磁盘与内存限制见搭建文档",
 "O-01 本地模型后端（降低 API 调用成本）；O-02 离线演示；O-03 交付可私有化部署的 AI 方案",
 "本机 Linux x86_64；RAM 7.9 GiB；磁盘空闲 9.7 GB；无独立 GPU；适合小尺寸模型，大模型需评估内存与磁盘",
 "模型选择须核对许可与用途；生产部署前评估并发、内存占用与备份策略。"),
("T-06", "Open WebUI", "open-webui/open-webui", "https://github.com/open-webui/open-webui",
 "面向 Ollama / OpenAI 兼容接口的 Web 对话界面",
 "可自托管；Python 3.12（uvx / pip）或 Docker 两种路径",
 "Python 3.12；或 Docker；后端数据持久化到数据目录；通过 OLLAMA_BASE_URL 连接 Ollama",
 "Open WebUI 许可证（要求保留品牌标识）；历史贡献沿用原许可证",
 "自托管免费；不内置模型，模型能力来自所连接的 Ollama 或外部 API",
 "Python 路径 uvx / pip 启动 → 浏览器访问 8080 → 连接本机 Ollama；Docker 路径见搭建文档",
 "O-02 作品集演示界面；O-08 客户对话界面基础；O-01 产品前端参考",
 "本机 Python 3.12.11 可用；未安装 Docker；RAM 7.9 GiB；界面本身资源占用低于模型服务",
 "镜像标签 main / slim / cuda / ollama 用途不同；连接远程 Ollama 时用环境变量指定地址。"),
]

cols = ["id","tool","repo","source_url","type","local_runnable","runtime_deps","license_status",
        "quota","minimal_path","mapped_opportunity","host_status","notes"]

os.makedirs(os.path.join(BASE, "data"), exist_ok=True)
with open(os.path.join(BASE, "data", "tools.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for t in TOOLS:
        w.writerow(dict(zip(cols, t)))

with open(os.path.join(BASE, "data", "tools.md"), "w", encoding="utf-8") as f:
    f.write("# 工具清单索引（Markdown 镜像，可粘贴 Notion）\n\n")
    f.write("以下判断基于公开 README；本机未实际启动服务，运行结果以实际环境为准。\n\n")
    f.write("| ID | 工具 | 类型 | 本地可运行性 | 映射机会 | 来源 |\n|---|---|---|---|---|---|\n")
    for t in TOOLS:
        d = dict(zip(cols, t))
        f.write(f"| {d['id']} | {d['tool']} | {d['type']} | {d['local_runnable']} | {d['mapped_opportunity']} | [链接]({d['source_url']}) |\n")

for t in TOOLS:
    print(t[0], t[1])
