# -*- coding: utf-8 -*-
"""Generate cases.csv and cases.md from captured public listings.
Only public title, URL, category, and source-page public description are recorded.
No original body text, images, screenshots, emails, or video scripts are copied.
"""
import csv, json, os, re, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPTURED = "2026-12-23"

# (url, original_title) captured from https://marketingexamples.com/ homepage listing
ME = [
("https://marketingexamples.com/social/zero-click","Same interview. 700x reach."),
("https://marketingexamples.com/creative/ketones","Posting seltzer. Making money."),
("https://marketingexamples.com/sales/lera","The saleswoman closing 33% of cold pitches"),
("https://marketingexamples.com/content/pizza-influencer","A full-time “pizza influencer”"),
("https://marketingexamples.com/copywriting/promise","One of these videos has 18M views"),
("https://marketingexamples.com/landing-page/trial","Should you offer a free trial?"),
("https://marketingexamples.com/ads/ugly","“Make Ugly Ads”"),
("https://marketingexamples.com/ads/tabs","The chocolate that goes viral every day"),
("https://marketingexamples.com/brand/tropicana","This rebrand cost Tropicana $55M"),
("https://marketingexamples.com/landing-page/rows","Rows' homepage test that doubled conversions"),
("https://marketingexamples.com/ads/adobe","Adobe's Perfect TikTok"),
("https://marketingexamples.com/copywriting/bou","Bou's Near-Perfect Google ad"),
("https://marketingexamples.com/brand/loom","How Loom Created a Category"),
("https://marketingexamples.com/copywriting/naming","Four (not boring) ways to name a new product line"),
("https://marketingexamples.com/sales/jason-cohen","The cold email that started a $100M / yr company"),
("https://marketingexamples.com/brand/reforge","Reforge and the Strategic Use of Language"),
("https://marketingexamples.com/copywriting/rhetorical-devices","One line. Eight Rhetorical Devices."),
("https://marketingexamples.com/landing-page/cta","Four ways to write a CTA"),
("https://marketingexamples.com/retention/raffle","I love this DTC retention strategy"),
("https://marketingexamples.com/landing-page/press-b","“Press B anytime to Buy”"),
("https://marketingexamples.com/creative/wooly-hats","Innocent’s Wooly Hats"),
("https://marketingexamples.com/landing-page/blinkist","I love Blinkist's free trial paywall"),
("https://marketingexamples.com/copywriting/adjectives","“How can I do the ad without any adjectives?”"),
("https://marketingexamples.com/landing-page/upsell","I love True Classic's upsell"),
("https://marketingexamples.com/content/subject-lines","Growth Design's 60% open rate"),
("https://marketingexamples.com/copywriting/feastables","Two million clicks from one email"),
("https://marketingexamples.com/sales/lizzy","Lizzy's email worked on me"),
("https://marketingexamples.com/referral/the-swirl","How the 🌀 took over LinkedIn"),
("https://marketingexamples.com/content/viral","How to approach viral content marketing"),
("https://marketingexamples.com/copywriting/sky-bet","Sky Bet's Perfect Offer"),
("https://marketingexamples.com/social/calvin-klein","70% of Calvin Klein's tweets are questions"),
("https://marketingexamples.com/ads/caliber","The most upvoted Reddit ad ever"),
("https://marketingexamples.com/seo/chamaripa","How Chamaripa turned celeb heights into shoe sales"),
("https://marketingexamples.com/landing-page/cta-warmth","Three ways to add warmth to your CTA"),
("https://marketingexamples.com/landing-page/guide","My step-by-step guide to landing pages that convert"),
("https://marketingexamples.com/content/search","Veed, Miro and Canva's strategy in one line"),
("https://marketingexamples.com/sales/dream-100","“The Dream 100”"),
("https://marketingexamples.com/social/innocent","Innocent know how to write copy"),
("https://marketingexamples.com/sales/step-by-step","One thousand replies to cold emails"),
("https://marketingexamples.com/creative/barbie","Barbie Newsjacking"),
("https://marketingexamples.com/landing-page/price-comparison","How Basecamp makes $99/month feel cheap"),
("https://marketingexamples.com/landing-page/wine-list","Wine List's Counterintuitive Pricing"),
("https://marketingexamples.com/sales/ppp","My favourite sales email pattern"),
("https://marketingexamples.com/social/ama","4 years. 4 AMA's. 1M views."),
("https://marketingexamples.com/social/founder-brand","Seven ways to build your “founder brand”"),
("https://marketingexamples.com/landing-page/meta-images","My favourite “Meta Images”"),
("https://marketingexamples.com/creative/typo-domains","10% of ARR from typo domains"),
("https://marketingexamples.com/ads/do-great-work","My new favourite agency ad"),
("https://marketingexamples.com/content/sweet-spot","The content marketing sweet spot"),
("https://marketingexamples.com/creative/cognitive-biases","Nine marketing examples that tap into cognitive biases"),
("https://marketingexamples.com/social/two-tweets","The tale of two Twitter strategies"),
("https://marketingexamples.com/content/vogue","How Vogue tapped 5M views from a 3 year old interview"),
("https://marketingexamples.com/sales/sticker-mule","Sticker Mule's plain text emails"),
("https://marketingexamples.com/retention/open-rate","A crash course in improving your open rate"),
("https://marketingexamples.com/content/clips","How to grow a YouTube channel in 2022"),
("https://marketingexamples.com/copywriting/math","Copywriting is more like math than you suspect"),
("https://marketingexamples.com/content/doac","Inside Steven Bartlett's ad library"),
("https://marketingexamples.com/landing-page/labels","Don't write “labels”..."),
("https://marketingexamples.com/sales/abandoned-cart","I love this abandoned cart hook"),
("https://marketingexamples.com/creative/zendesk","My favourite indie rock band"),
("https://marketingexamples.com/brand/ag1","AG1's welcome offer is idiot-proof"),
("https://marketingexamples.com/ads/leo","An influencer ad that doesn't SUCK"),
("https://marketingexamples.com/creative/angostura","Why is the Angostura bitters label too big?"),
("https://marketingexamples.com/social/zero-likes","A crafty social media giveaway"),
("https://marketingexamples.com/creative/peak-design","A brilliant response to Amazon cloning your product"),
("https://marketingexamples.com/brand/klopp","How Jürgen Klopp makes fans smile"),
("https://marketingexamples.com/social/arcteryx","Arc'teryx's TikTok Fame"),
("https://marketingexamples.com/social/billboards","I love Billboards designed for social"),
("https://marketingexamples.com/brand/chewy","How Chewy delights customers"),
("https://marketingexamples.com/landing-page/pricing","Refactoring UI: A lesson in high prices"),
("https://marketingexamples.com/social/fast","How brands make friends on Twitter"),
("https://marketingexamples.com/content/giphy","Using GIPHY for free brand awareness"),
("https://marketingexamples.com/social/easy-to-sum-up","If you want to grow on social make yourself easy to sum up"),
("https://marketingexamples.com/seo/table-of-contents","A Table of Contents can work wonders for SEO"),
("https://marketingexamples.com/social/product-hunt","How I got 2,000 new subscribers from Product Hunt"),
("https://marketingexamples.com/seo/cronitor","Cronitor's Little Side-Project"),
("https://marketingexamples.com/content/kapwing-youtube","Kapwing's YouTube strategy"),
("https://marketingexamples.com/content/sharing","How I promote my content"),
("https://marketingexamples.com/social/lil-nas-x","The marketing genius of Lil Nas X"),
("https://marketingexamples.com/copywriting/conversational","My guide to conversational copywriting"),
("https://marketingexamples.com/landing-page/titles","How to write a landing page title"),
("https://marketingexamples.com/brand/personal","People Warm to People, Not Brands"),
("https://marketingexamples.com/brand/asos","One Tweet. Eighty media placements."),
("https://marketingexamples.com/referral/gillette","A simple idea that’s makes Gillette $60M/yr"),
("https://marketingexamples.com/social/twitter-inspiration","My Twitter Inspiration Handbook"),
("https://marketingexamples.com/copywriting/tips","17 tips for great copywriting"),
("https://marketingexamples.com/copywriting/psychology-of-persuasion","27 words that sum up the psychology of copywriting"),
("https://marketingexamples.com/seo/grubhub-link-building","Grubhub's link building strategy"),
("https://marketingexamples.com/ads/signal","Signal's Instagram Ads"),
("https://marketingexamples.com/brand/real","Real Marketing"),
("https://marketingexamples.com/social/molly-mae","£8k Instagram Giveaway → 1M followers"),
("https://marketingexamples.com/seo/digital-pr","A crash course in getting press and building links"),
("https://marketingexamples.com/ads/neiman","Neiman's magazine ads"),
("https://marketingexamples.com/brand/ladbaby","How LadBaby started a movement"),
("https://marketingexamples.com/landing-page/email-subscribers","How to build a website which converts email subscribers"),
("https://marketingexamples.com/ads/experiments","A story about my dad and PPC ads"),
("https://marketingexamples.com/brand/tesla","The genius of Tesla's marketing strategy"),
("https://marketingexamples.com/content/taylordle","Taylordle"),
("https://marketingexamples.com/landing-page/rewrites","Rewriting landing pages with a pro copywriter"),
("https://marketingexamples.com/sales/convert-kit","How Convert Kit grew from $1.5k to $100k MRR"),
]

GH = [
("https://intl.growthhackers.com/guides/growth-marketing","What Is Growth Marketing?","Framework","指南","GrowthHackers 公开指南：增长营销是以实验和数据驱动获取、激活、留存与变现客户的方法论概述。","public-guide"),
("https://intl.growthhackers.com/guides/aarrr-framework","The AARRR Framework (Pirate Metrics)","Framework","指南","GrowthHackers 公开指南：AARRR（获取、激活、留存、推荐、收入）漏斗诊断与实验优先级框架。","public-guide"),
("https://podcast.growthhackers.com/episode/turning-bad-channels-into-high-value-acquisition-engines","EP 7 · Turning “Bad” Channels into High-Value Acquisition Engines","Podcast","播客","公开简介：把常被低估的自由职业者市场作为定制软件获客主渠道；渠道因竞争假设偏差而被低估。","public-podcast"),
("https://podcast.growthhackers.com/episode/episode-08","EP 8 · Forms Are Broken: Why CRMs Ruined the Contact Page","Podcast","播客","公开简介：现代表单偏向喂给 CRM 而非识别买家意图；讨论从收集原始数据转向捕捉真实购买意图。","public-podcast"),
("https://podcast.growthhackers.com/episode/episode-05","EP 5 · Creating and bringing in the market a physical product","Podcast","播客","公开简介：实体产品从设计到生活方式品牌的过程，讨论硬件落地与设计优先的定位。","public-podcast"),
("https://podcast.growthhackers.com/episode/real-estate-empire","EP 3 · Building a Real Estate Empire","Podcast","播客","公开简介：营销与销售融合、漏斗理解，以及用 AI 提示词加速落地页与视觉素材制作。","public-podcast"),
("https://podcast.growthhackers.com/episode/episode-09","EP 9 · The Hidden Technology Behind Smart Cities","Podcast","播客","公开简介：地理空间技术、AI、无人机、三维建模与数字孪生如何影响城市设计与基础设施。","public-podcast"),
("https://podcast.growthhackers.com/episode/episode-10","EP 10 · How AI Is Reinventing Property Ownership","Podcast","播客","公开简介：讨论 AI 与房产“数字护照”如何简化房产信息管理与所有权记录。","public-podcast"),
("https://podcast.growthhackers.com/episode/episode-06","EP 6 · Mastering the Human Shift to Digital","Podcast","播客","公开简介：数字化首先是沟通与领导力问题，而非单纯技术问题；传统业务向数字文化转型。","public-podcast"),
]

# Reviewed samples: id -> (channel, brand, summary_zh, evidence_status)
REVIEWED = {
"ME-001": ("社交信息流", "访谈内容二次分发", "同一访谈素材由创始人账号在信息流内闭环重发，减少外链跳转，提升触达与互动。", "public-detail-reviewed"),
"ME-007": ("付费广告", "obvi", "低成本、生活化广告素材并行多版本测试，以迭代速度换取有效创意命中率。", "public-detail-reviewed"),
"ME-010": ("官网首页", "Rows", "首页直接使用可操作的产品界面替代介绍型文案，缩短理解产品到上手使用的距离。", "public-detail-reviewed"),
"ME-028": ("社群推荐", "Generalist 社群", "用一个可复制的身份符号在个人主页公开传播，吸引同好查找并加入社群，形成推荐循环。", "public-detail-reviewed"),
"ME-099": ("互动内容", "Holy Swift Podcast", "围绕粉丝文化热点推出轻量猜词小游戏，借势流量反哺播客订阅与品牌曝光。", "public-detail-reviewed"),
}

rows = []
idx = 1
for url, title in ME:
    cat = url.split("/")[3]
    cid = f"ME-{idx:03d}"
    ov = REVIEWED.get(cid)
    rows.append({
        "id": cid,
        "source_site": "Marketing Examples",
        "source_url": url,
        "original_title": title,
        "category": cat,
        "channel": ov[0] if ov else "",
        "brand_or_subject": ov[1] if ov else "",
        "tactic_summary_zh": ov[2] if ov else "",
        "evidence_status": ov[3] if ov else "public-listing-only",
        "captured_at": CAPTURED,
        "tags": "",
        "notes": "仅记录首页公开标题与分类；详情未做正文摘录，复盘时须再次核对来源页面。" if not ov else "已完成原创中文复盘，见 samples/ 目录；数字均为来源页面披露、未独立核验。",
    })
    idx += 1

for url, title, cat, channel, summary, status in GH:
    rows.append({
        "id": f"GH-{len([r for r in rows if r['source_site']=='GrowthHackers'])+1:03d}",
        "source_site": "GrowthHackers",
        "source_url": url,
        "original_title": title,
        "category": cat,
        "channel": channel,
        "brand_or_subject": "",
        "tactic_summary_zh": summary,
        "evidence_status": status,
        "captured_at": CAPTURED,
        "tags": "",
        "notes": "公开页面信息；GrowthHackers 社区帖子需注册登录，未纳入本库。",
    })

cols = ["id","source_site","source_url","original_title","category","channel",
        "brand_or_subject","tactic_summary_zh","evidence_status","captured_at","tags","notes"]

os.makedirs(os.path.join(BASE,"data"), exist_ok=True)
with open(os.path.join(BASE,"data","cases.csv"),"w",newline="",encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in rows: w.writerow(r)

# Markdown mirror table (Notion / GitHub friendly)
with open(os.path.join(BASE,"data","cases.md"),"w",encoding="utf-8") as f:
    f.write("# 案例索引表（Markdown 镜像，可直接粘贴进 Notion 表格）\n\n")
    f.write(f"抓取日期：{CAPTURED}　|　案例总数：{len(rows)}\n\n")
    f.write("| ID | 来源 | 分类 | 原标题 | 渠道 | 中文策略摘要 | 证据状态 | 来源链接 |\n")
    f.write("|---|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write(f"| {r['id']} | {r['source_site']} | {r['category']} | {r['original_title']} | {r['channel']} | {r['tactic_summary_zh']} | {r['evidence_status']} | [链接]({r['source_url']}) |\n")

print("rows:", len(rows))
print("ME:", len(ME), "GH:", len(GH))
