---
layout: default
title: "Horizon Summary: 2026-12-11 (EN)"
date: 2026-12-11
lang: en
---

> From 32 items, 10 important content pieces were selected

---

**Technology News**
1. [OpenAI describes textGrain watermarking for AI-generated text](#item-tech-news-1) ⭐️ 8.0/10
2. [iDroid Aims to Run iOS 27 as an Android App](#item-tech-news-2) ⭐️ 7.0/10
3. [Cloudflare to withdraw 1.1.1.1 DNS service from Belgium](#item-tech-news-3) ⭐️ 7.0/10
4. [Datasette Plugin Runs Local Qwen Models for Data Analysis](#item-tech-news-4) ⭐️ 7.0/10
5. [Researchers claim Lean-verified proof of symmetric q-stability conjecture](#item-tech-news-5) ⭐️ 7.0/10
6. [AISI: Kimi K3.1 Pro Matches Claude Mythos 5 in Simulated Cyberattacks](#item-tech-news-6) ⭐️ 7.0/10
7. [DeepSeek reportedly weighs $250 billion Shanghai IPO](#item-tech-news-7) ⭐️ 7.0/10
8. [TRACE Act Proposes Identity Checks for Some AI Model Transfers](#item-tech-news-8) ⭐️ 7.0/10
9. [YMTC reportedly plans four new factories in Wuhan](#item-tech-news-9) ⭐️ 7.0/10
10. [Danish Facebook Alternative Theta Exceeds User Goal in Two Days](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI describes textGrain watermarking for AI-generated text](https://cdn.openai.com/pdf/5355b4b4-9738-4fb1-9027-5c1cbbc4200c/textgrain-entropy-calibrated-watermarking-for-language-model-text-dec-2026.pdf) ⭐️ 8.0/10

OpenAI and researchers from the University of Pennsylvania and Yale have published a paper describing textGrain, a text-watermarking technique. They report detecting about 90% of unedited watermarked GPT-5.4 text, falling to 47.26% after 20% of words were randomly deleted; the latter result was higher than those reported for SynthID-Text and TextSeal. The source does not specify false-positive rates.

telegram · zaihuapd · Dec 10, 06:30

**「Background」** Horizon’s October 6 digest reported that OpenAI planned to add invisible watermarks to some ChatGPT and Codex text in the EU and let research institutions apply for detection tools. The new paper describes a technique used in that rollout.

**「Availability」** The technique is already used for eligible ChatGPT and Codex text outputs in the EU, while API customers can opt in on supported models. The reported drop after word deletion limits its reliability on edited text.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/eu-text-provenance/">2026-10-06 — OpenAI 将在欧盟为部分 AI 生成文本添加隐形水印</a></li>

</ul>
</details>

**Tags**: `#AI watermarking`, `#language models`, `#AI detection`, `#research`

---

<a id="item-tech-news-2"></a>
### [iDroid Aims to Run iOS 27 as an Android App](https://github.com/tiann/iDroid) ⭐️ 7.0/10

iDroid is a project presented as a way to run iOS 27 as an app on Android. The supplied material does not specify how it works or which devices it supports.

hackernews · jeswin · Dec 10, 04:39 · [Discussion](https://news.ycombinator.com/item?id=50833569)

**「Build requirements」** Building iDroid requires a Mac with Xcode, whose iOS SDK builds components that run inside iOS. It also requires Android SDK platform 36, NDK 29, and other development tools.

**「Community discussion」** One commenter reported that iOS ran but that swipe gestures, the camera, and Wi-Fi did not work, making it useful as a demo rather than a practical system. Another suggested automated iOS testing on non-Apple ARM hardware as a potential use, though that capability was not established.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/tiann/iDroid">GitHub - tiann/iDroid</a></li>

</ul>
</details>

**Tags**: `#iOS`, `#Android`, `#Operating Systems`, `#Developer Tools`

---

<a id="item-tech-news-3"></a>
### [Cloudflare to withdraw 1.1.1.1 DNS service from Belgium](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) ⭐️ 7.0/10

Cloudflare says it will stop providing its 1.1.1.1 public DNS service in Belgium on January 2, 2027, so users with IP addresses located there will no longer be able to resolve domains through the service. A Brussels court ordered Cloudflare, Google and Cisco to block allegedly infringing sites through their public DNS services at the request of DAZN and The 12th Player, with fines of €100,000 per day for noncompliance. Cloudflare says it has appealed.

hackernews · janee · Dec 10, 10:10 · [Discussion](https://news.ycombinator.com/item?id=50836021)

**「Background」** A public DNS resolver translates domain names into IP addresses for users and devices. DNS blocking prevents a resolver from returning normal results for specified domains; it does not remove the underlying websites.

**「What users can do」** Affected users who rely on 1.1.1.1 will need another DNS resolver to continue resolving domain names; devices with hardcoded settings may be difficult or impossible to reconfigure.

**「Discussion」** One commenter highlighted the risk that routers, thermostats and other devices with hardcoded resolvers could stop resolving domains without an obvious explanation. Another criticized enforcing copyright restrictions at the DNS resolution layer.

**Tags**: `#DNS`, `#Cloudflare`, `#Internet regulation`, `#Network infrastructure`

---

<a id="item-tech-news-4"></a>
### [Datasette Plugin Runs Local Qwen Models for Data Analysis](https://simonwillison.net/2026/Dec/9/running-local-llms/) ⭐️ 7.0/10

Simon Willison introduced datasette-llama-server, a Datasette plugin that runs local models through a llama.cpp llama-server subprocess and makes them available to Datasette Agent. He demonstrated Qwen 3.5 4B \(2.7 GB\) and Qwen 4 35B-A3B \(58.8 GB\) answering data questions and building a custom dashboard with Datasette Apps. The workflow can run entirely offline once the models are installed.

rss · Simon Willison · Dec 9, 23:56

**「Background」** Datasette Agent provides an interface for prompting models to explore data in Datasette. Datasette Apps can be used alongside it to build custom dashboards.

**Tags**: `#Datasette`, `#Local LLMs`, `#llama.cpp`, `#Data Analysis`

---

<a id="item-tech-news-5"></a>
### [Researchers claim Lean-verified proof of symmetric q-stability conjecture](https://arxiv.org/abs/2612.11578) ⭐️ 7.0/10

Adel Javanmard, Vahab Mirrokni and David P. Woodruff claim to have proved the Boolean-function symmetric q-stability conjecture for q ∈ \[1/2, 9\] and correlation ρ ∈ \[-1, 1\]. Their arXiv paper says the theorems were formally verified in Lean 4, with code in the google-research GitHub repository. The authors also say the q range cannot be extended beyond either endpoint.

telegram · zaihuapd · Dec 10, 08:30

**「Background」** The symmetric q-stability conjecture concerns when Boolean functions determined by a single input bit, known as dictator functions, maximize a measure of stability under noise among balanced Boolean functions.

<details><summary>References</summary>
<ul>
<li><a href="https://vibemathlab.com/news/q-stability-conjecture-lean-google-gemini-billion-lines-2026-12">q-stability conjecture proved to q = 9 in 1.78 billion lines ...</a></li>
<li><a href="https://www.researchgate.net/publication/384928936_Local_Optimality_of_Dictator_Functions_with_Applications_to_Courtade--Kumar_and_Li--Medard_Conjectures">(PDF) Local Optimality of Dictator Functions with Applications to...</a></li>

</ul>
</details>

**Tags**: `#布尔函数`, `#形式化验证`, `#Lean 4`, `#理论计算机科学`

---

<a id="item-tech-news-6"></a>
### [AISI: Kimi K3.1 Pro Matches Claude Mythos 5 in Simulated Cyberattacks](https://x.com/AISecurityInst/status/2130331607638872158) ⭐️ 7.0/10

The UK AI Security Institute \(AISI\) says Moonshot AI’s Kimi K3.1 Pro performed comparably to Claude Mythos 5 across three simulated cyberattack tests, making it the first open-weight model to reach that level in its assessments. In the Doing Life test, Kimi succeeded in 3 of 10 attempts, compared with 2 for Mythos 5; Kimi succeeded once in 10 attempts on a harder test, and neither model defeated Zero Energy. The models were tested through their APIs without jailbreaks or modifications, and Kimi did not refuse any hacking task. AISI cautioned that the limited number of attempts and lack of active defenses prevent firm conclusions about small differences or real-world attack capability.

telegram · zaihuapd · Dec 10, 10:00

**「Background」** Open-weight models make their trained parameters available, unlike closed-weight models. AISI said it estimated in July that the strongest open-weight models lagged the closed-weight frontier on offensive cyber tasks by four to seven months; it says that gap has broadly held as capabilities have increased.

**「Why it matters」** AISI’s finding suggests that an open-weight model can now match a closed model’s performance in these particular simulated offensive cyber tasks, although the tests do not establish how it would perform against active defenses.

<details><summary>References</summary>
<ul>
<li><a href="https://x.com/AISecurityInst/status/2130331607638872158">AI Security Institute (AISI) on X: &quot;Kimi K3.1 Pro performs ...</a></li>

</ul>
</details>

**Tags**: `#AI安全`, `#网络攻击`, `#开放权重模型`, `#模型评测`

---

<a id="item-tech-news-7"></a>
### [DeepSeek reportedly weighs $250 billion Shanghai IPO](https://www.reuters.com/world/china/deepseek-weighs-250-billion-ipo-valuation-filing-by-early-february-people-say-2026-12-10/) ⭐️ 7.0/10

DeepSeek plans to apply for a listing on Shanghai’s STAR Market by February 6, 2027, targeting a valuation of about $250 billion, Reuters reported, citing people familiar with the matter. The sources said a listing could follow in mid-2027 if regulatory review is accelerated, but neither the timetable nor the valuation has been finalized. DeepSeek was valued at more than 600 billion yuan, or approximately $90 billion, after a funding round in October 2026.

telegram · zaihuapd · Dec 10, 12:15

**「Background」** Horizon’s September 25 digest reported that DeepSeek was pursuing a Shanghai Stock Exchange listing alongside a financing round; the latest report adds a proposed filing deadline and target valuation. Reuters says DeepSeek’s valuation exceeded 600 billion yuan \(about $90 billion\) after an October 2026 financing round.

<details><summary>References</summary>
<ul>
<li><a href="https://weibo.com/1642634100/RjAoNli86">2026-09-25 — 🤖 DeepSeek 年化营收破 10 亿美元，调价未造成客户流失</a></li>

</ul>
</details>

**Tags**: `#DeepSeek`, `#人工智能`, `#科创板`, `#IPO`, `#企业估值`

---

<a id="item-tech-news-8"></a>
### [TRACE Act Proposes Identity Checks for Some AI Model Transfers](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) ⭐️ 7.0/10

U.S. lawmakers introduced the bipartisan TRACE Act on December 9, proposing identity checks for people uploading or downloading certain AI models and tools on hosting platforms. The proposal would cover models, agents and hacking tools associated with countries of concern, including China, Iran and North Korea, as well as models meeting a U.S. Commerce Department capability threshold. Platforms that fail to comply could face fines of up to $50,000, while individuals could face fines of up to $10,000.

telegram · zaihuapd · Dec 10, 13:22

**「Background」** Know your customer \(KYC\) refers to identifying and verifying users, a practice commonly associated with financial services. Model-hosting platforms can make AI model files available for users to download and run themselves, rather than providing access only through a hosted service.

**「Potential impact」** If enacted, the proposal could require developers to verify their identities before transferring covered tools through platforms such as GitHub and Hugging Face. The applicable threshold and final effects remain uncertain.

**Tags**: `#AI 监管`, `#开源模型`, `#身份核验`, `#美国立法`, `#网络安全`

---

<a id="item-tech-news-9"></a>
### [YMTC reportedly plans four new factories in Wuhan](https://equity.jiji.com/market_watch/2026120800504) ⭐️ 7.0/10

YMTC plans to build four new factories in Wuhan, bringing its total to seven, according to people familiar with the matter. The factories would be completed in stages starting in 2027. The report says increased production could put downward pressure on NAND flash prices, potentially affecting manufacturers such as Kioxia, but it provides no capacity or investment figures.

telegram · zaihuapd · Dec 10, 15:53

**「Background」** NAND flash is nonvolatile memory used to store data in devices such as SSDs and smartphones. A November report said YMTC’s third Wuhan facility was expected to begin wafer production by the end of 2026, with construction of a fourth scheduled to start in 2027.

<details><summary>References</summary>
<ul>
<li><a href="https://eastasiabrief.com/semiconductors/ymtc-targets-70-domestic-tool-share-300-layer-wuhan-1213">YMTC targets 70% domestic tool share for 300-layer Wuhan fab</a></li>

</ul>
</details>

**Tags**: `#长江存储`, `#NAND 闪存`, `#半导体制造`, `#供应链`

---

<a id="item-tech-news-10"></a>
### [Danish Facebook Alternative Theta Exceeds User Goal in Two Days](https://maccus.fr/en/theta-danish-social-network/) ⭐️ 6.0/10

Danish nonprofit social network Theta reportedly exceeded its two-year user target in two days. The available account does not specify the target or the number of users.

hackernews · qznc · Dec 10, 11:14 · [Discussion](https://news.ycombinator.com/item?id=50836606)

**「Background」** Social networks benefit from network effects: a service becomes more useful when the people and groups a user wants to reach are already there. A Danish commenter said Facebook hosts groups for local clubs, schools and neighbors, making it difficult for some people to leave.

**「Community discussion」** One commenter welcomed Theta’s focus on groups, saying local organizations keep many Danes on Facebook. Others questioned whether early signups would translate into lasting use and whether donations could sustain the network’s ongoing costs.

**Tags**: `#social networks`, `#nonprofit technology`, `#user adoption`, `#online communities`

---