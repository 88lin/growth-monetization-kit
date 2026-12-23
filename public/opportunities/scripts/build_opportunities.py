# -*- coding: utf-8 -*-
"""Generate opportunities.csv and opportunities.md.
Scoring: 1-5, higher better. Weighted: certainty 0.35, upside 0.25, cost 0.20, difficulty 0.20.
All entries derive only from public README/TOC of the four source repos; no income figures are promised.
"""
import csv, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = {"cost": 0.20, "difficulty": 0.20, "certainty": 0.35, "upside": 0.25}

REPOS = {
    "GOOFISH": ("Usagi-org/ai-goofish-monitor", "https://github.com/Usagi-org/ai-goofish-monitor"),
    "DATASETS": ("awesomedata/awesome-public-datasets", "https://github.com/awesomedata/awesome-public-datasets"),
    "HANDBOOK": ("XiaomingX/ai-money-maker-handbook", "https://github.com/XiaomingX/ai-money-maker-handbook"),
    "REMOTE": ("lukasz-madon/awesome-remote-job", "https://github.com/lukasz-madon/awesome-remote-job"),
}

# id, name, repo_key, category, cost, difficulty, certainty, upside, fit, customers, payment, compliance, notes
OPPS = [
("O-01", "垂类 AI 微工具 / 插件 / 模板（小 SaaS）", "HANDBOOK", "独立开发 · 产品",
 5, 4, 4, 4, "高", "垂直小团队、创作者、电商/内容商家；有明确重复痛点的细分场景",
 "订阅制月费、一次性授权、插件市场分成、定制开发费",
 "只用合规可商用的模型 API 与素材；不打包转售第三方付费课程/模板",
 "对应手册中的「SaaS 化工具」「插件与模板开发」「聚焦特定需求的 AI 工具」；先做单功能小工具，不做通用平台。"),
("O-02", "开源项目 + 技术内容矩阵，承接部署 / 咨询 / 定制", "HANDBOOK", "独立开发 · 内容与口碑",
 5, 3, 3, 4, "高", "开源使用者、中小企业技术负责人、需要落地 AI 工作流的团队",
 "部署与配置服务费、技术咨询费、赞助/捐赠、付费模板或教程",
 "开源协议遵守原仓库 LICENSE；不把他人开源项目包装成自有产品售卖；教程不泄露客户私有数据",
 "对应手册「开源赚流量」思路；GitHub 仓库 + 博客/短视频教程形成内容资产，咨询与定制是后续变现环节。"),
("O-03", "远程开发接单 / 自由职业（含 AI 工作流外包）", "REMOTE", "自由职业 · 外包",
 5, 4, 5, 3, "高", "海外远程团队、中小企业、需要自动化脚本或小工具的客户",
 "项目制报价、按小时计费、里程碑分期付款",
 "平台规则与税务合规；不承接作弊、爬取风控绕过、侵权素材类需求",
 "资源来自 awesome-remote-job 的职位板与自由职业板块；先从已有技术栈匹配的小项目切入，积累评价。"),
("O-04", "公开数据集整理 → 垂类数据包 / 检索小工具", "DATASETS", "数据 · 产品",
 4, 3, 2, 3, "中", "研究者、独立开发者、小型分析团队；需要结构化公开数据的人群",
 "数据包一次性售卖或订阅、检索工具订阅、定制数据整理服务",
 "仅使用公开可访问且许可允许再分发的数据；逐条保留来源与许可说明；不抓取需授权或个人隐私数据",
 "基于 awesome-public-datasets 的公开分类（Finance、Healthcare、NLP、TimeSeries、Transportation 等）做二次整理与检索。"),
("O-05", "垂直监控 / 上新提醒工具（监控类开源思路复用）", "GOOFISH", "独立开发 · 工具",
 4, 3, 3, 3, "中", "需要价格、库存、岗位、内容更新提醒的个人或小团队",
 "自用免费引流；多任务/通知渠道等高级功能订阅；为特定客户定制监控脚本",
 "遵守目标平台服务条款与 robots/访问频率限制；不绕过登录风控、不采集隐私信息；仅监控公开页面",
 "参考 ai-goofish-monitor 的任务管理、筛选条件、多渠道通知、定时调度等公开功能设计；选题须落在允许自动化访问的场景。"),
("O-06", "AI 图文 / 视觉内容批量生产（头像、壁纸、表情包、绘本、效果图）", "HANDBOOK", "内容 · 创作",
 4, 4, 2, 2, "低", "个人用户、小商家、自媒体账号；需求分散、价格竞争激烈",
 "单件售卖、定制图套餐、平台流量分成",
 "素材与模型输出版权合规；不生成侵权 IP 形象；不冒充真人肖像",
 "手册列出的方向之一；开发者杠杆弱、同质化高，适合作为内容练手，不建议作为首选主线。"),
("O-07", "远程全职岗位求职（收入基线，非副业）", "REMOTE", "就业 · 远程岗位",
 5, 3, 4, 3, "中", "招聘远程岗位的科技公司、AI/ML 团队、外包与产品团队",
 "全职薪资；不属于副业变现，作为稳定收入底盘",
 "简历与经历真实；不伪造项目与评价",
 "来自 awesome-remote-job 的职位板、公司清单、社区与通讯栏目；与副业方向并行准备。"),
("O-08", "企业 AI 自动化流程咨询与部署（报表、周报、Agent 工作流）", "HANDBOOK", "服务 · 咨询",
 4, 2, 3, 4, "中", "传统中小企业、运营/销售团队；有重复报表、沟通、文档流程的组织",
 "诊断咨询费、流程搭建项目费、后续维护月费",
 "客户数据脱敏与权限约定；不承诺替代法律/财务等专业判断；交付物归属写入合同",
 "对应手册「AI 自动化工作流」「AI 咨询与顾问」；上手难度较高，需要行业理解与沟通能力，适合有工作经验后切入。"),
]

cols = ["id","opportunity","source_repo","source_url","category","cost_score","difficulty_score",
        "certainty_score","upside_score","weighted_score","developer_fit","customers","payment_model",
        "compliance_note","notes"]

rows = []
for o in OPPS:
    cid, name, rk, cat, cost, diff, cert, up, fit, cust, pay, comp, notes = o
    repo_name, repo_url = REPOS[rk]
    score = round(cost*W["cost"] + diff*W["difficulty"] + cert*W["certainty"] + up*W["upside"], 3)
    rows.append({
        "id": cid, "opportunity": name, "source_repo": repo_name, "source_url": repo_url,
        "category": cat, "cost_score": cost, "difficulty_score": diff, "certainty_score": cert,
        "upside_score": up, "weighted_score": score, "developer_fit": fit, "customers": cust,
        "payment_model": pay, "compliance_note": comp, "notes": notes,
    })

rows.sort(key=lambda r: -r["weighted_score"])

os.makedirs(os.path.join(BASE, "data"), exist_ok=True)
with open(os.path.join(BASE, "data", "opportunities.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows: w.writerow(r)

with open(os.path.join(BASE, "data", "opportunities.md"), "w", encoding="utf-8") as f:
    f.write("# 机会评估索引（Markdown 镜像，可粘贴 Notion）\n\n")
    f.write("评分 1–5，越高越好；加权得分 = 确定性 35% + 收入空间 25% + 成本 20% + 上手难度 20%。\n\n")
    f.write("| 排名 | ID | 机会方向 | 分类 | 成本 | 难度 | 确定性 | 收入空间 | 加权得分 | 开发者匹配 | 来源 |\n")
    f.write("|---|---|---|---|---|---|---|---|---|---|---|\n")
    for i, r in enumerate(rows, 1):
        f.write(f"| {i} | {r['id']} | {r['opportunity']} | {r['category']} | {r['cost_score']} | {r['difficulty_score']} | {r['certainty_score']} | {r['upside_score']} | {r['weighted_score']} | {r['developer_fit']} | [链接]({r['source_url']}) |\n")

for r in rows:
    print(r["id"], r["weighted_score"], r["developer_fit"], r["opportunity"])
