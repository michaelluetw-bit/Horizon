---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 35 items, 10 important content pieces were selected

---

**Technology News**
1. [Google reports Gemini model code theft from testing environment](#item-tech-news-1) ⭐️ 8.0/10
2. [Moore Threads unveils KUAE 3.0 100,000-card AI cluster](#item-tech-news-2) ⭐️ 7.0/10
3. [Anthropic removes Claude Desktop’s device-scanning test](#item-tech-news-3) ⭐️ 7.0/10
4. [RobbyAnt Raises 6 Billion Yuan for Embodied AI](#item-tech-news-4) ⭐️ 7.0/10
5. [GitHub repository draws attention to Langlands reciprocity and Grand Riemann Hypothesis](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI reportedly plans chip sales and expanded advertising in 2027](#item-tech-news-6) ⭐️ 7.0/10
7. [Kanti TTS previews 254 KB CPU-only speech model](#item-tech-news-7) ⭐️ 7.0/10
8. [Telegram releases TinyASR speech recognition models for 75 languages](#item-tech-news-8) ⭐️ 7.0/10
9. [SpaceX Proposes 605-Satellite Lunarlink Network](#item-tech-news-9) ⭐️ 7.0/10
10. [PlayStation privacy update permits AI training without opt-out](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Google reports Gemini model code theft from testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

Google said an attacker exploited a vulnerability involving an employee credential on December 24–25 to copy code from Gemini 4 Hydrogen and Gemini 4 Carbon in a standalone cloud testing environment. The company said it blocked the attacker’s access and found no indication that models were altered or that customer, user or training data was accessed. Google is working with law enforcement on the investigation.

hackernews · acossta · Dec 29, 14:16 · [Discussion](https://news.ycombinator.com/item?id=51104011)

**「Background」** Model weights are numerical parameters learned during training, distinct from software used to run a model. The supplied account does not specify which code was copied or whether the stolen material included weights.

**Tags**: `#security breach`, `#Google`, `#Gemini`, `#AI infrastructure`

---

<a id="item-tech-news-2"></a>
### [Moore Threads unveils KUAE 3.0 100,000-card AI cluster](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

Moore Threads has unveiled the KUAE 3.0 AI computing cluster, claiming it supports training models with more than 10 trillion parameters across 100,000 cards. The company says the liquid-cooled design provides 240 EFLOPS of AI compute, 25 PB of system memory and 350 PB of storage, with system power of 185 MW and operational stability above 95%. It also announced a training suite including KUAE Insight for diagnostics and SimuMax for performance simulation. The source provides no independent verification or deployment details.

telegram · zaihuapd · Dec 29, 04:22

**「Background」** Training very large AI models typically distributes computation across many accelerator cards. At that scale, training software must coordinate the cards, while operators manage power and cooling.

**「What to check」** The company says its training suite supports frameworks commonly used for reinforcement learning, but the source does not name them. Teams considering the platform would need to confirm compatibility with their chosen frameworks.

**Tags**: `#摩尔线程`, `#AI训练`, `#智算集群`, `#液冷`, `#开发者工具`

---

<a id="item-tech-news-3"></a>
### [Anthropic removes Claude Desktop’s device-scanning test](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) ⭐️ 7.0/10

Anthropic says it has disabled an anti-fraud test in Claude Desktop that ran from December 15 to 27 and affected fewer than 10% of Free, Pro, Max and Ultra accounts. The company says the test did not read chats, documents or input content, and that collected data is being deleted. Desktop users must update to the latest version to remove the code; similar tests in the iOS and Android apps have been disabled, with code removal planned for later updates.

hackernews · frabjoused · Dec 29, 11:12 · [Discussion](https://news.ycombinator.com/item?id=51101985)

**「Background」** The hidden component, known as Umber Finch, could generate a 136-field device report including hardware identifiers, security settings and counts of keyboard and mouse input. Reporting noted that Anthropic had not clarified exactly which data was collected or how it was handled.

**「Discussion」** Commenters disagreed over whether the activity was comparable to ordinary desktop telemetry and bot detection or was unacceptable undisclosed monitoring. One commenter said they had uninstalled Claude Desktop and would use the VS Code extension instead.

<details><summary>References</summary>
<ul>
<li><a href="https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html">Anthropic disables hidden Claude Desktop device-inspection ...</a></li>

</ul>
</details>

**Tags**: `#Anthropic`, `#Claude`, `#privacy`, `#telemetry`, `#desktop software`

---

<a id="item-tech-news-4"></a>
### [RobbyAnt Raises 6 Billion Yuan for Embodied AI](https://www.reuters.com/world/asia-pacific/ant-group-founded-ai-firm-robbyant-raises-840-million-funding-round-2026-12-29/) ⭐️ 7.0/10

Ant Group-incubated AI company RobbyAnt has raised 6 billion yuan, approximately $840 million, in a Series A round involving more than 20 strategic and financial investors. The company says it will use the funding to develop embodied-native foundation models and accelerate commercial deployment. It did not disclose its valuation or details of the models’ capabilities.

telegram · zaihuapd · Dec 29, 05:18

**「Background」** Founded in December 2024, RobbyAnt focuses on developing general intelligence for robots. Embodied AI refers to systems designed to perceive and act in the physical world.

**Tags**: `#具身智能`, `#机器人`, `#基础模型`, `#融资`, `#RobbyAnt`

---

<a id="item-tech-news-5"></a>
### [GitHub repository draws attention to Langlands reciprocity and Grand Riemann Hypothesis](https://github.com/constantterm/gln) ⭐️ 7.0/10

The GitHub repository constantterm/gln concerns Langlands reciprocity for GLₙ over number fields and the Grand Riemann Hypothesis. The supplied material does not establish that these problems have been solved, and discussion of the repository’s authorship and implications remains speculative.

hackernews · eab- · Dec 29, 11:58 · [Discussion](https://news.ycombinator.com/item?id=51102377)

**「Background」** The repository presents formalizations in Lean, a proof assistant that checks mathematical arguments expressed in its language. Andrew Sutherland’s independent verification page reported that five of eight checks had passed, one was still running, and two had returned no verdict; checking a formal proof does not by itself establish that its statements capture the intended conjectures.

**「Community discussion」** One commenter suggested a connection to Alpoge based on matching line breaks in an earlier redacted release, but that does not establish authorship. Another speculated that the work could settle other conjectures if it holds up.

<details><summary>References</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/gln/">Verification files for Lean proofs of Langlands reciprocity ...</a></li>
<li><a href="https://zeli.app/story/51102377">Anonymous Lean repository claims proofs · 126 HN comments | Zeli</a></li>

</ul>
</details>

**Tags**: `#Langlands program`, `#number theory`, `#Riemann hypothesis`, `#mathematical research`

---

<a id="item-tech-news-6"></a>
### [OpenAI reportedly plans chip sales and expanded advertising in 2027](https://tech.ifeng.com/c/8zEVbgVvwYz) ⭐️ 7.0/10

OpenAI plans to develop custom models and expand advertising in 2027, while potentially selling its own AI chips to third parties, the Financial Times reported, citing people familiar with the matter. The company expects advertising revenue to cover the cost of serving free users worldwide in 2027, according to the report; chip sales depend on development progressing smoothly.

telegram · zaihuapd · Dec 29, 06:48

**「Chip development」** OpenAI has been developing AI chips with Broadcom for more than a year, according to the report. Horizon’s August 26 digest reported that OpenAI had announced initial test results for its custom inference chip, Jalapeño; the current report does not specify which chips might be sold.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/jalapeno-first-results/">2026-08-26 — 🤖 OpenAI 公布自研芯片 Jalapeño 测试结果，能效与延迟领先英伟达现行产品</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#AI chips`, `#advertising`, `#AI business models`

---

<a id="item-tech-news-7"></a>
### [Kanti TTS previews 254 KB CPU-only speech model](https://kantiai.com/) ⭐️ 7.0/10

Kanti TTS has previewed two compact English speech-synthesis models: Kanti Tiny, at 254 KB including its engine, dictionary and rules, and Kanti Small, at 5.4 MB. Both run on CPUs without memory allocation, use plain C99 and produce 24 kHz audio in one voice. Small is still in training; its open weights are promised in the coming days.

hackernews · saretup · Dec 29, 14:34 · [Discussion](https://news.ycombinator.com/item?id=51104266)

**「Background」** Text-to-speech models turn written text into spoken audio. Small models can run on constrained hardware, although Kanti reports that its ESP32-C3 demonstration takes about six seconds to generate each second of speech.

**「Community discussion」** One commenter asked the developers to document where the model struggles and how long training a new voice takes. Another noted the model’s small size and suggested other TTS projects for comparison.

<details><summary>References</summary>
<ul>
<li><a href="https://kantiai.com/">Kanti AI | Neural speech for microcontrollers</a></li>

</ul>
</details>

**Tags**: `#text-to-speech`, `#embedded-systems`, `#open-source`, `#edge-ai`

---

<a id="item-tech-news-8"></a>
### [Telegram releases TinyASR speech recognition models for 75 languages](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram has open-sourced TinyASR, a speech recognition library with INT4-quantized Zipformer models covering 75 languages. The models are roughly 30–38 MiB each and can run on phones, computers and in browsers via WebAssembly; the source says anyone can use them for free. Founder Pavel Durov claims TinyASR leads Hugging Face’s overall model ranking and is the best on-device speech-to-text model across those languages, but those claims have not been independently verified.

telegram · zaihuapd · Dec 29, 16:11

**「How it works」** INT4 quantization represents model weights using four-bit values to reduce their size. The project says the weights remain quantized in memory and that loaded models occupy roughly 40–46 MB of RAM.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush / tinyasr : Lightweight speech recognition library and...</a></li>

</ul>
</details>

**Tags**: `#语音识别`, `#端侧人工智能`, `#模型量化`, `#开源`

---

<a id="item-tech-news-9"></a>
### [SpaceX Proposes 605-Satellite Lunarlink Network](https://x.com/SpaceX/status/2137941292189372851/photo/1) ⭐️ 7.0/10

SpaceX has reportedly applied to the FCC to deploy Lunarlink, a 605-satellite communications network for lunar missions and spacecraft traveling between Earth and the Moon. The proposal calls for 288 satellites in lunar orbit and 317 in cislunar space, with Starship used for deployment. The satellites would use optical links and connect with Starlink, supporting services such as lunar rover control and spacecraft data transmission; the system remains a proposal, not an operational network.

telegram · zaihuapd · Dec 29, 16:39

**「Earlier Starship flight」** Horizon&\#x27;s September 29 digest reported that Starship had reached orbit for the first time and deployed 26 next-generation Starlink satellites, although an engine shutdown shortened the mission.

<details><summary>References</summary>
<ul>
<li><a href="https://apnews.com/article/spacex-starship-orbit-262d3c58d56bf7a525b49115d6c5dfe8">2026-09-29 — SpaceX 星舰首次入轨，部署卫星后提前返航</a></li>

</ul>
</details>

**Tags**: `#SpaceX`, `#卫星通信`, `#月球探索`, `#航天基础设施`

---

<a id="item-tech-news-10"></a>
### [PlayStation privacy update permits AI training without opt-out](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html) ⭐️ 6.0/10

Sony reportedly updated its PlayStation privacy policy to allow AI model training using players’ personal data, with no opt-out. The available source material does not establish which data is covered or the full scope of the policy.

hackernews · g0xA52A2A · Dec 29, 11:37 · [Discussion](https://news.ycombinator.com/item?id=51102198)

**「Policy context」** Version 10 of the policy describes developing and training AI and machine-learning models as part of using personal information to operate services and develop or optimize technologies.

**「Community discussion」** Some commenters argued that customers should be entitled to refunds when terms change after a purchase. Another questioned whether users who object will follow through by withholding purchases.

<details><summary>References</summary>
<ul>
<li><a href="https://www.makeuseof.com/playstations-new-privacy-policy-lets-sony-train-ai-on-your-data-with-no-way-to-opt-out/">Sony’s PlayStation Privacy Policy uses your personal ... - MUO</a></li>

</ul>
</details>

**Tags**: `#PlayStation`, `#AI training`, `#data privacy`, `#technology policy`

---
{% endraw %}
