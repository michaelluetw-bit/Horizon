---
layout: default
title: "Horizon Summary: 2026-12-15 (EN)"
date: 2026-12-15
lang: en
---

> From 30 items, 10 important content pieces were selected

---

**Technology News**
1. [Microsoft 365 Services Degraded by West Europe Network Issue](#item-tech-news-1) ⭐️ 7.0/10
2. [HCP Terraform reportedly remains down after the weekend](#item-tech-news-2) ⭐️ 7.0/10
3. [GitHub Sponsors payout delays linked to review backlog](#item-tech-news-3) ⭐️ 7.0/10
4. [ByteDance releases Seed3D 3.0 with up to 8K textures](#item-tech-news-4) ⭐️ 7.0/10
5. [Google rolls out Gemini agent with persistent conversations](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI rolls out Skydive for ChatGPT on macOS](#item-tech-news-6) ⭐️ 7.0/10
7. [OpenAI Skydive Demo Suggests Hands-Free Computer Use](#item-tech-news-7) ⭐️ 6.0/10
8. [DeepSeek-V4.1-Flash-1214 Update](#item-tech-news-8) ⭐️ 6.0/10
9. [Arm permits community site to continue operating](#item-tech-news-9) ⭐️ 6.0/10
10. [Campaign Urges Congress to Oppose ID Checks for Open Models](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Microsoft 365 Services Degraded by West Europe Network Issue](https://status.cloud.microsoft/#2026-12-14) ⭐️ 7.0/10

A Microsoft status update shared by a commenter reports a network-level issue in West Europe affecting multiple Microsoft 365 services. Most reports came from Europe, but the full scope and root cause remained under investigation as of 15:15 UTC on December 14. Microsoft said it was reviewing diagnostics and failover options; it did not report that failover had occurred.

hackernews · rmedaer · Dec 14, 15:21 · [Discussion](https://news.ycombinator.com/item?id=50891222)

**「Background」** Failover shifts services or traffic to alternative infrastructure when their usual systems are impaired.

**「Community reports」** One commenter reported roughly 40% errors for 50 minutes on West Europe endpoints running in an Azure Kubernetes Service cluster, while equivalent North Europe workloads showed no change. The commenter suspected Azure Front Door routing, but that cause was not established by the status update.

**Tags**: `#Microsoft 365`, `#service outage`, `#networking`, `#cloud infrastructure`

---

<a id="item-tech-news-2"></a>
### [HCP Terraform reportedly remains down after the weekend](https://status.hashicorp.com/) ⭐️ 7.0/10

HCP Terraform, formerly Terraform Cloud, reportedly remained unavailable after the weekend. A commenter cited a status-page update expecting restoration by 8 p.m. EST on Monday and requiring a customer re-enablement step; the supplied material does not confirm restoration or establish the cause.

hackernews · Atreiden · Dec 14, 12:58 · [Discussion](https://news.ycombinator.com/item?id=50889233)

**「Background」** HCP Terraform, previously known as Terraform Cloud, is HashiCorp’s hosted infrastructure management platform. Horizon’s December 12 digest reported that the service had been suspended for security hardening after unauthorized access; a quoted HashiCorp update said a small subset of customers had been affected and notified directly.

**「Community discussion」** One commenter argued that teams should retain a way to deploy when their CI service is unavailable. Another said they had subscribed to status updates but had not received notification emails.

<details><summary>References</summary>
<ul>
<li><a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844">2026-12-10 — HashiCorp Reports Unauthorized Access to HCP Terraform</a></li>
<li><a href="https://twitter.com/GergelyOrosz/status/2131369752366821563">2026-12-12 — HCP Terraform remains suspended after unauthorized access</a></li>

</ul>
</details>

**Tags**: `#Terraform`, `#service outage`, `#infrastructure as code`, `#deployment resilience`

---

<a id="item-tech-news-3"></a>
### [GitHub Sponsors payout delays linked to review backlog](https://tadhglewis.dev/github-sponsors-not-paid/) ⭐️ 7.0/10

Some open-source maintainers have experienced delayed GitHub Sponsors payouts. A GitHub team member attributed some delays to a backlog of manual reviews and said the company is working through pending reviews, including those for maintainers who have not contacted support. GitHub says the delays are unrelated to a separate issue with one-time sponsorship amounts.

hackernews · tadhglewis · Dec 14, 11:52 · [Discussion](https://news.ycombinator.com/item?id=50888574)

**「Background」** Tadhg Lewis says GitHub Sponsors withheld his A$750 Tailscale sponsorship for 131 days in 2025, and that he reported the payout problem that year.

**「Community discussion」** One commenter argued that maintainers should receive interest on late payouts to compensate for the lost opportunity to invest the money.

<details><summary>References</summary>
<ul>
<li><a href="https://tadhglewis.dev/github-sponsors-not-paid/">GitHub Sponsors is still not paying thousands of dollars to ...</a></li>
<li><a href="https://news.lavx.hu/article/github-sponsors-still-owes-open-source-developers-thousands-of-dollars">GitHub Sponsors still owes open source developers thousands ...</a></li>

</ul>
</details>

**Tags**: `#GitHub Sponsors`, `#open source`, `#maintainer funding`, `#payment delays`

---

<a id="item-tech-news-4"></a>
### [ByteDance releases Seed3D 3.0 with up to 8K textures](https://seed.bytedance.com/zh/seed3d_3_0) ⭐️ 7.0/10

ByteDance has released Seed3D 3.0, a 3D generation model that it says supports geometry resolutions up to 4K and texture resolutions up to 8K. It accepts one to six reference images from different viewpoints and supports semantic component separation, completion of occluded areas, and independent refinement of selected components while preserving their spatial positions. The model is available in Jimeng, with an API planned for Volcano Engine.

telegram · zaihuapd · Dec 14, 12:34

**「Background」** In 3D modeling, geometry defines an object’s shape, while textures describe its surface appearance. ByteDance says Seed3D 3.0’s Medium setting matches the geometry generation level of its predecessor, Seed3D 2.0.

**「What changes for users」** Users can supply multiple reference views and refine individual parts without changing their positions. The model offers five geometry precision settings; ByteDance claims the Medium setting matches Seed3D 2.0’s geometry generation level.

**Tags**: `#3D generation`, `#generative AI`, `#ByteDance`, `#computer vision`

---

<a id="item-tech-news-5"></a>
### [Google rolls out Gemini agent with persistent conversations](https://9to5google.com/2026/12/14/gemini-app-agent/) ⭐️ 7.0/10

Google is rolling out a free Gemini agent in Australia, Canada, South Korea and the United States on the web, Android, iOS, macOS and Windows. Accessible through a new Agent tab, it can continue conversation threads, proactively send messages, work with Gmail, Calendar and Drive, and support Gemini Live. In the US, it can also browse the web, make calls and shop using Google Pay; key actions such as sending messages or completing purchases require one-click or voice approval. Google plans to expand availability to more countries early next year.

telegram · zaihuapd · Dec 14, 17:26

**「Background」** An AI agent can use connected apps and other tools to carry out tasks on a user’s behalf, rather than only answer questions.

**「Community discussion」** One commenter quoted an availability notice saying the agent is for users aged 18 or older with personal Google accounts. Another said the inability to access multiple Google accounts from one account was a reason to keep using Claude instead.

**Tags**: `#Gemini`, `#AI agents`, `#Google`, `#AI assistants`

---

<a id="item-tech-news-6"></a>
### [OpenAI rolls out Skydive for ChatGPT on macOS](https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use) ⭐️ 7.0/10

OpenAI is rolling out Skydive, a ChatGPT macOS upgrade that can operate apps, edit files and work in a browser on users’ behalf. Based on GPT-6.1 Terra, it can process live screen video and voice, and display text, drawings and annotations over the screen. OpenAI claims it is up to 17 times faster than its previous computer-use capability and completes OSWorld 2.1 tasks in about two minutes, versus 11 minutes for the previous approach; the report does not provide testing methods or independent verification. The feature is rolling out to Pro users outside the European Economic Area, Switzerland and the UK, as well as business premium users.

telegram · zaihuapd · Dec 14, 19:11

**「Background」** Computer-use agents interact with a computer’s graphical interface on a user’s behalf, rather than only answering questions in chat.

**「Permissions and privacy」** Skydive requests permission before actions such as sending messages or permanently deleting files. OpenAI says captured images, video and audio are not stored or retained, although interaction transcripts or action logs may be saved if safety mechanisms flag a risk.

**Tags**: `#OpenAI`, `#ChatGPT`, `#电脑操控`, `#AI 智能体`, `#macOS`

---

<a id="item-tech-news-7"></a>
### [OpenAI Skydive Demo Suggests Hands-Free Computer Use](https://openai.com/index/meet-skydive/) ⭐️ 6.0/10

An OpenAI Skydive demo appears to show hands-free computer use, according to the supplied account and viewer comments. The available material does not establish its technical capabilities, availability, or compatibility.

hackernews · amima · Dec 14, 19:02 · [Discussion](https://news.ycombinator.com/item?id=50895017)

**「Background」** Computer-use assistants can operate desktop applications through actions such as clicking, typing, and navigating, rather than requiring users to perform each input themselves.

**「Discussion」** Commenters questioned whether voice commands offer enough precision for everyday computing and expressed concerns about privacy and dependence on a private company. One viewer suggested that the demo overemphasized commands relative to time spent reading and researching.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/meet-skydive/">Meet Skydive - OpenAI</a></li>

</ul>
</details>

**Tags**: `#AI assistants`, `#voice interfaces`, `#computer use`, `#human-computer interaction`

---

<a id="item-tech-news-8"></a>
### [DeepSeek-V4.1-Flash-1214 Update](https://api-docs.deepseek.com/zh-cn/updates/) ⭐️ 6.0/10

A Hacker News post points to an update named DeepSeek-V4.1-Flash-1214 in DeepSeek’s documentation. The source content was not available, so the model’s release details, availability, and capabilities could not be verified.

hackernews · dares2573 · Dec 14, 12:40 · [Discussion](https://news.ycombinator.com/item?id=50889013)

**「Background」** Before this update, DeepSeek upgraded V4.1 Flash to version 1017 across its API, web service and app. API users could access that version through the deepseek-flash model name.

**「Community discussion」** One commenter reported that a vision benchmark improved from an F1 score of 0.43 with Flash 1017 to 0.61 with the new model; another reported faster, cheaper performance on one code-analysis prompt. These reports are not independently verified, and a commenter argued that benchmarks often fail to capture the trade-offs between quality, cost, and speed.

<details><summary>References</summary>
<ul>
<li><a href="https://api-docs.deepseek.com/updates/">Change Log | DeepSeek API Docs</a></li>

</ul>
</details>

**Tags**: `#DeepSeek`, `#large language models`, `#coding agents`, `#AI benchmarks`

---

<a id="item-tech-news-9"></a>
### [Arm permits community site to continue operating](https://arm.jonpalmisc.com/?date=20261214) ⭐️ 6.0/10

Arm has given permission for a community site to keep operating after previously requesting its discontinuation. The supplied details do not explain the terms of the resolution.

hackernews · tech234a · Dec 14, 18:28 · [Discussion](https://news.ycombinator.com/item?id=50894458)

**「Background」** Jon’s Arm Reference had previously announced that it would close on December 4, 2026. Its operator said Arm’s lawyers had demanded that the site be taken down or face legal action.

**「Community discussion」** One commenter reported that the landing page had been updated with copyright details and an explicit description of the site as a community resource. Another welcomed the resolution, while a third wished Arm’s internal account were available.

<details><summary>References</summary>
<ul>
<li><a href="https://arm.jonpalmisc.com/latest_sysreg/AArch64-pir_el1">PIR_EL1 | Jon&#x27;s Arm Reference</a></li>

</ul>
</details>

**Tags**: `#Arm`, `#community resources`, `#copyright`, `#developer tools`

---

<a id="item-tech-news-10"></a>
### [Campaign Urges Congress to Oppose ID Checks for Open Models](https://osaidefense.org/campaigns/stop-the-trace-act/) ⭐️ 6.0/10

An advocacy campaign is urging Congress to oppose identity checks for open AI models. The supplied material does not describe the proposed legislation or specify how such checks would work.

hackernews · bilsbie · Dec 14, 16:32 · [Discussion](https://news.ycombinator.com/item?id=50892409)

**「Background」** The proposed bipartisan TRACE Act, introduced by Reps. Josh Gottheimer and John Moolenaar, would require platforms such as Hugging Face and GitHub to verify users accessing certain powerful open-weight AI models. Open-weight models make their trained parameters available for others to download and run.

**「Community discussion」** One commenter argued that ID checks could miss attackers who use stolen credentials or someone else’s computing resources. Another objected to the growing use of face scans and other sensitive identity data as a condition of accessing online services.

<details><summary>References</summary>
<ul>
<li><a href="https://www.yahoo.com/news/politics/articles/trace-act-put-kyc-open-140724835.html?fr=sycsrp_catchall">TRACE Act Would Put KYC on Open-Weight AI Downloads - Yahoo</a></li>
<li><a href="https://cryptobriefing.com/trace-act-open-source-ai-identity-verification/">Gottheimer and Moolenaar introduce TRACE Act to require ...</a></li>

</ul>
</details>

**Tags**: `#AI policy`, `#Open models`, `#Identity verification`, `#Privacy`

---