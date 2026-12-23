# 搭建文档（Linux 云主机 · 前置条件 / 命令 / 目录 / 启动方式）

> 本文件只给出公开 README 中的官方安装路径与前置条件；**本机未实际启动以下服务，不虚构运行结果**。命令执行前请先核对本机依赖与磁盘 / 内存余量。

## 0. 本机环境快照（检测时间：本次任务）

| 项目 | 检测结果 | 对选型的影响 |
|---|---|---|
| 系统 | Linux x86_64（Debian 6.6 内核） | 与 README 中 Linux / Docker 路径兼容 |
| CPU / 内存 | 4 核 / 7.9 GiB RAM | 满足 Dify 最低 2 核 4 GiB 要求；本地大模型须选小尺寸 |
| 磁盘 | 空闲约 9.7 GB，无 swap | 模型镜像、数据库与备份空间有限，启动前先估算体积 |
| Python | 3.12.11 | 满足 Open WebUI 的 Python 3.12 路径 |
| Node.js | v22.24.0 | 可作为 n8n 非 Docker 路径的运行前提（需以官方文档复核） |
| Docker | **未安装** | n8n / Dify / Open WebUI 的 Docker 路径当前不可用；Dify 官方自托管依赖 Docker Compose |

## 1. 建议目录结构

在用户主目录下规划一个工作台根目录（本交付文档不自动创建服务数据目录）：

```
ai-workbench/
├── ollama/            # Ollama 模型数据（默认位于 ~/.ollama，可由环境变量迁移）
├── open-webui/        # Open WebUI 对话与配置数据（DATA_DIR 指定）
├── n8n/               # n8n 工作流导出 JSON、流程说明文档；凭证不入库
├── dify/              # Dify 仓库与 docker compose 配置（部署时克隆）
├── workflows/         # 各自动化流程的导出文件与备注
├── docs/              # 本机运行记录、排障笔记、备份清单
└── backups/           # 配置与导出流程的定期备份
```

---

## 2. T-01 n8n — 工作流自动化平台

### 前置条件
- README 快速路径：Docker 守护进程；默认本地 SQLite 存储，无需额外数据库。
- 备选：Node.js 运行环境（非 Docker 安装方式以 n8n 官方文档为准；本机 Node 22 已具备，待复核后使用）。
- 本机现状：Docker 未安装；Docker 路径暂不可执行。

### 官方 README 命令（Docker）

```bash
# 创建数据卷
docker volume create n8n_data

# 启动容器
docker run -it --rm --name n8n -p 5678:5678 \
  -v n8n_data:/home/node/.n8n \
  docker.n8n.io/n8nio/n8n
```

### 启动 / 停止 / 数据位置
- 启动：执行上方 `docker run`；浏览器访问 `http://localhost:5678`（服务成功启动后才可访问，本机未验证）。
- 停止：终端 `Ctrl-C`；`--rm` 容器退出后不保留容器层，数据保存在 `n8n_data` 数据卷。
- 流程备份：在画布中导出工作流 JSON，存入 `workflows/` 目录。

### 验证项（服务启动后再执行）
- 画布可打开；示例节点可连接；导出 / 导入工作流正常。
- 许可证：商用前阅读仓库 `LICENSE.md`（Sustainable Use License），确认使用场景符合条款。

---

## 3. T-02 Dify — LLM 应用 / RAG / Agent 平台

### 前置条件（README 明确要求）
- Docker 守护进程；Docker Compose v2.35.0 或更高版本；OpenSSL；
- 至少 2 CPU 核、4 GiB 内存；本机 4 核 / 7.9 GiB 满足最低要求；
- 本机现状：Docker 未安装，**当前不具备官方自托管前置条件**。

### 官方 README 命令（Docker Compose）

```bash
git clone https://github.com/langgenius/dify.git
cd dify/docker
cp .env.example .env

# 生成令牌并写入 .env 中 DIFY_AGENT_LOCAL_SANDBOX_AUTH_TOKEN
openssl rand -hex 32

docker compose up -d
docker compose ps --all
```

### 启动 / 停止 / 数据位置
- 启动：`docker compose up -d`；首次初始化后访问 `http://localhost/install` 完成设置（本机未验证）。
- 停止：`docker compose down`；升级时保留既有 `.env` 并按仓库 `docker/README.md` 的升级指南操作。
- 数据：Compose 数据卷与 `docker/.env`；部署前规划备份策略。

### 验证项（服务启动后再执行）
- `init_permissions` 一次性服务退出码为 0；初始化页面可完成；模型供应商配置可保存。
- 资源提醒：社区版不含企业版 SSO、角色权限等功能；模型调用费用取决于所接模型。

---

## 4. T-03 public-apis / T-04 free-for-dev — 资源目录（无需安装）

### 使用方式
- **public-apis**：按分类检索公开 REST API；接入前阅读端点文档、认证方式、限流与许可；不存储或转卖第三方 API 数据。
- **free-for-dev**：按基础设施、数据库、托管、分析等分类筛选免费层服务；原型阶段用于降低现金成本；正式上线前复核免费额度、期限与条款变化。
- 两者都是清单目录，不产生本机运行服务；条目来自社区维护，不代表提供方官方背书。

---

## 5. T-05 Ollama — 本地大模型运行时

### 前置条件
- Linux 主机；模型运行所需内存随模型大小变化；本机无独立 GPU，CPU 推理速度有限；磁盘空闲 9.7 GB，拉取模型前先核对模型体积。
- 模型权重各自附带许可证，商用前须核对用途与再分发限制。

### 官方 README 命令（Linux）

```bash
# 安装
curl -fsSL https://ollama.com/install.sh | sh

# 拉取并运行一个小尺寸模型（示例名称以官方模型库为准，先确认体积与许可）
ollama pull <model>
ollama run <model>
```

### 服务 / 数据位置 / 接口
- 默认 REST API：`http://127.0.0.1:11434`；供 Open WebUI、n8n、Dify 等工具连接。
- 模型与配置默认目录：`~/.ollama/`；迁移位置通过对应环境变量设置。
- 后台进程由安装脚本注册的系统服务管理；停止方式以本机进程管理机制为准，不在文档中虚构命令输出。

### 验证项（启动后再执行）
- `ollama list` 可看到已拉取模型；API 健康检查返回响应；对话可返回结果。
- 内存提醒：同时加载多个模型会叠加占用；并发与生产部署前需做内存压测。

---

## 6. T-06 Open WebUI — Web 对话界面

### 前置条件
- 路径 A（Python）：Python 3.12；本机 3.12.11 满足。
- 路径 B（Docker）：Docker 守护进程；本机当前未安装。
- 通常连接本机 Ollama；也可通过 `OLLAMA_BASE_URL` 指向其他 Ollama 服务。

### 官方 README 命令（Python）

```bash
# 方式一：uvx（需先具备 uv）
DATA_DIR=~/.open-webui uvx --python 3.12 open-webui@latest serve

# 方式二：pip
pip install open-webui
open-webui serve
```

### 官方 README 命令（Docker）

```bash
docker run -d -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

### 启动 / 停止 / 数据位置
- Python 路径：访问 `http://localhost:8080`；Docker 路径：访问 `http://localhost:3000`（本机未验证）。
- 数据持久化在 `DATA_DIR`（Python）或 `open-webui` 卷（Docker）。
- 连接远程 / 容器内 Ollama：设置 `OLLAMA_BASE_URL=http://host.docker.internal:11434`。
- 镜像标签选择：`main` 标准、`slim` 轻量、`cuda` 带 GPU、`ollama` 内置 Ollama；无 NVIDIA 显卡时不使用 GPU 标签。

### 验证项（启动后再执行）
- 登录 / 注册流程可打开；模型列表来自所连接 Ollama；一次对话可完成往返。

---

## 7. 本机当前未完成 / 未验证事项

- Docker 未安装：n8n、Dify、Open WebUI 的 Docker 路径均未执行；安装 Docker 前不要假设服务已可用。
- 未拉取任何 Ollama 模型；未实测内存占用、推理速度与 API 响应时间。
- 以上命令来自公开 README；版本更新后参数可能变化，执行前以仓库当前 README 与官方文档为准。
- 凭证、API Key 不写入仓库文档；使用本机环境变量或不入库的本地配置文件管理。
