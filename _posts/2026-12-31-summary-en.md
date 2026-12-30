---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 38 items, 10 important content pieces were selected

---

**Technology News**
1. [Ladybird becomes available for Windows](#item-tech-news-1) ⭐️ 7.0/10
2. [glibc local privilege-escalation flaw reported fixed](#item-tech-news-2) ⭐️ 7.0/10
3. [Terminal fingerprinting beyond TERM=xterm-256color](#item-tech-news-3) ⭐️ 7.0/10
4. [Alibaba releases Qwen-Audio-4 speech model family](#item-tech-news-4) ⭐️ 7.0/10
5. [California customers to get right to human support](#item-tech-news-5) ⭐️ 7.0/10
6. [Oracle reportedly arranges Broadcom loan for OpenAI chips](#item-tech-news-6) ⭐️ 7.0/10
7. [SpaceX reportedly used Anthropic models to train Grok](#item-tech-news-7) ⭐️ 7.0/10
8. [Qwen releases Image 3.5 for generation and multi-turn editing](#item-tech-news-8) ⭐️ 7.0/10
9. [Paper presents a formally verified WebAssembly compiler](#item-tech-news-9) ⭐️ 7.0/10
10. [Xiaomi-Robotics-2 drives robots through 20-hour factory run](#item-tech-news-10) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Ladybird becomes available for Windows](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

Ladybird is now available for Windows. The release brings the independent browser engine to another desktop platform.

hackernews · frabjoused · Dec 30, 16:50 · [Discussion](https://news.ycombinator.com/item?id=51120999)

**「Earlier alpha」** The Windows alpha is available to download starting with version 2026.53.0. Horizon’s November 24 digest reported that Ladybird’s first alpha was available for macOS and Linux, with warnings that some sites would not work and the browser could crash.

**「Community discussion」** One commenter reported using Ladybird as a rendering backend for a terminal graphics framework and argued that it is well suited to embedding. Another reported that, on macOS, some graphics-heavy sites and a WebAssembly musical instrument felt slower than in Chrome.

<details><summary>References</summary>
<ul>
<li><a href="https://ladybird.org/posts/windows-alpha/">Ladybird is now available for Windows - Ladybird</a></li>
<li><a href="https://ladybird.org/posts/alpha/">2026-11-24 — Ladybird releases first browser alpha</a></li>

</ul>
</details>

**Tags**: `#Ladybird`, `#Windows`, `#Browser Engines`, `#Web Rendering`

---

<a id="item-tech-news-2"></a>
### [glibc local privilege-escalation flaw reported fixed](https://x.com/sysxplore/status/2138055330793693479) ⭐️ 7.0/10

A report says a 26-year-old glibc flaw involving UTF-7 error-message handling allowed local users to gain root privileges on Ubuntu, Debian and Fedora during Wakefield’s testing. It says the flaw was fixed on December 8, but does not identify affected versions or establish that changing a language setting alone is sufficient for exploitation.

telegram · zaihuapd · Dec 30, 05:37

**「Background」** glibc provides core C library functionality used by Linux programs. Wakefield identifies the flaw as CVE-2026-136270 and describes translated error-message text being passed to a formatting function.

**「What users should do」** The flaw affects local privilege boundaries, including programs that run with elevated privileges. Fixes are reported available for Ubuntu and Debian; users should check their distribution’s security updates and install the corrected glibc package.

<details><summary>References</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE -2026-136270 · Wakefield</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>
<li><a href="https://linuxsecurity.com/features/glibc-vulnerability-ubuntu-debian-privilege-escalation">glibc Privilege Escalation: Ubuntu and Debian Fixes Explained</a></li>

</ul>
</details>

**Tags**: `#Linux`, `#glibc`, `#本地提权`, `#漏洞修复`

---

<a id="item-tech-news-3"></a>
### [Terminal fingerprinting beyond TERM=xterm-256color](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 7.0/10

A presentation examines what identifying information terminal emulators may reveal when they receive crafted escape sequences. The video itself was not supplied for review, so its specific findings cannot be verified from the available material.

hackernews · ryan-c · Dec 30, 13:37 · [Discussion](https://news.ycombinator.com/item?id=51118740)

**「Background」** Terminal escape sequences can control the display or request responses from a terminal emulator. Earlier security research examined command injection through window-title responses; the presentation shifts the focus to information leaks.

**「Community discussion」** Commenter jquast said terminals can be identified by differences in how they measure Unicode character widths, even when they do not identify themselves. They also reported that the latency of automatic cursor-position responses can indicate which terminal emulator is in use.

<details><summary>References</summary>
<ul>
<li><a href="https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/playlist">Playlist for &quot;40C3: Model Citizens&quot; - media.ccc.de</a></li>

</ul>
</details>

**Tags**: `#terminal emulators`, `#fingerprinting`, `#privacy`, `#escape sequences`

---

<a id="item-tech-news-4"></a>
### [Alibaba releases Qwen-Audio-4 speech model family](https://www.ithome.com/1/049/656.htm) ⭐️ 7.0/10

Alibaba has released Qwen-Audio-4, a family of models for real-time voice interaction, speech synthesis and speech recognition, with APIs available through the Qwen AI platform. The TTS model supports 138 languages and 24 dialects and reportedly ranks first on Artificial Analysis leaderboards for speech synthesis and voice cloning. The source reports a 2.16% Chinese error rate without benchmark details; Live pricing starts at 0.18 yuan per minute, and some post-training used Alibaba’s T-Head Zhenwu 810 chip.

telegram · zaihuapd · Dec 30, 07:04

**「Background」** An earlier model, Qwen-Audio-3.1-TTS-Plus, also ranked first in two Artificial Analysis text-to-speech arenas as of December 1, according to OpenLux.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openlux.ai/ai-news/378">Qwen - Audio -3.1- TTS -Plus: No. 1 Twice, by 4 and 19 Elo | OpenLux</a></li>

</ul>
</details>

**Tags**: `#Qwen`, `#speech synthesis`, `#speech recognition`, `#multimodal AI`, `#AI APIs`

---

<a id="item-tech-news-5"></a>
### [California customers to get right to human support](https://www.washingtonpost.com/nation/2026/12/30/california-is-giving-customers-right-speak-human/) ⭐️ 7.0/10

California customers will soon have a right to speak with a human, according to The Washington Post’s headline. The available article information does not specify which businesses or services are covered.

hackernews · cainxinth · Dec 30, 14:15 · [Discussion](https://news.ycombinator.com/item?id=51119124)

**「Background」** According to a legal analysis, the law takes effect January 1, 2027, and applies to certain large businesses. It requires a simple way to request human assistance and good-faith efforts to meet response and wait-time standards.

**「Community discussion」** One commenter described being unable to resolve a neobank account problem through its AI-driven email support, while another argued that laws should require good support outcomes rather than mandate human agents. Others questioned whether human agents would help if they lacked authority to resolve problems.

<details><summary>References</summary>
<ul>
<li><a href="https://www.hunton.com/hunton-retail-law-resource/californias-new-chatbot-law-requires-human-customer-service-access">California’s New Chatbot Law Requires Human Customer-Service ...</a></li>

</ul>
</details>

**Tags**: `#California regulation`, `#customer support`, `#AI chatbots`, `#technology policy`

---

<a id="item-tech-news-6"></a>
### [Oracle reportedly arranges Broadcom loan for OpenAI chips](https://www.cnbc.com/2026/12/30/oracle-broadcom-financing-openai-chips.html) ⭐️ 7.0/10

Oracle has arranged to borrow up to $15.7 billion from Broadcom to buy OpenAI’s Jalapeño chips and could lease them to OpenAI, The Information reported, citing two people familiar with the matter. Regulatory filings by the two companies disclosed matching terms but did not identify the other company or the chips.

telegram · zaihuapd · Dec 30, 07:31

**「Background」** Horizon’s December 17 digest reported that Jalapeño was OpenAI’s first self-designed chip and had been submitted to an AgentX test.

<details><summary>References</summary>
<ul>
<li><a href="https://x.com/SemiAnalysis_/status/2132922319513239687">2026-12-17 — OpenAI Jalapeño Shows 17.1× Nvidia Efficiency in One Test</a></li>

</ul>
</details>

**Tags**: `#AI芯片`, `#甲骨文`, `#博通`, `#OpenAI`, `#基础设施融资`

---

<a id="item-tech-news-7"></a>
### [SpaceX reportedly used Anthropic models to train Grok](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) ⭐️ 7.0/10

SpaceX engineers covertly used Anthropic models in Grok training, prompting complaints from Anthropic executives and access restrictions, according to a New York Times report. In November, SpaceX and Tesla engineers were told that access to Anthropic models was being immediately disabled; a project involving hundreds of SpaceX data labelers training Grok was also shut down. Tesla employees and some SpaceX engineers regained access days later, but those involved in Grok training remained blocked, and Anthropic gained audit rights.

hackernews · mraniki · Dec 30, 18:09 · [Discussion](https://news.ycombinator.com/item?id=51121955)

**「Background」** Horizon’s December 21 digest reported that Anthropic planned to restrict the use of Claude to help pretrain new AI models, though the proposed restriction’s timing and scope were unclear. The available account does not establish a connection between that reported plan and the SpaceX access restrictions.

**「Community discussion」** One commenter questioned whether the article established that SpaceX used distillation, rather than merely discussing the technique alongside model use for training. Other commenters argued that training on another model’s outputs should be permitted, though those views do not establish its legal status.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html">2026-12-21 — Anthropic Reportedly Plans Claude Pretraining Restrictions</a></li>

</ul>
</details>

**Tags**: `#Grok`, `#Anthropic`, `#AI model training`, `#SpaceX`

---

<a id="item-tech-news-8"></a>
### [Qwen releases Image 3.5 for generation and multi-turn editing](https://x.com/Alibaba_Qwen/status/2138184689110405281) ⭐️ 7.0/10

Qwen has released Qwen-Image-3.5, a model for text-to-image generation, image-to-image generation and multi-turn editing. Qwen says it can use up to 10 reference images, output transparent RGBA images, render text in dozens of languages and maintain pixel-level consistency through more than 100 editing rounds; the source provides no independent benchmarks for those claims. Input costs $0.008 per image at either 1K or 2K resolution, while output costs $0.012 per 1K image or $0.024 per 2K image.

telegram · zaihuapd · Dec 30, 09:56

**「Background」** Horizon’s September 21 digest reported that Qwen Image 2.1 was an open-weight text-to-image model with native transparency support. Image 3.5 adds a unified generation and editing offering, though the current source does not specify its license.

<details><summary>References</summary>
<ul>
<li><a href="https://qwen.ai/blog?id=qwen-image-2.1">2026-09-21 — Qwen Image 2.1</a></li>

</ul>
</details>

**Tags**: `#Qwen`, `#image generation`, `#image editing`, `#multimodal AI`

---

<a id="item-tech-news-9"></a>
### [Paper presents a formally verified WebAssembly compiler](https://arxiv.org/abs/2612.42643) ⭐️ 7.0/10

A paper presents a WebAssembly compiler described as fast and formally verified. The supplied material does not include benchmark results or details of the compiler’s proof.

hackernews · matt\_d · Dec 30, 07:55 · [Discussion](https://news.ycombinator.com/item?id=51115843)

**「Background」** Formal verification uses mathematical proofs to establish that an implementation meets a specification. The resulting guarantees depend on both the specification and the assumptions used in the proof.

**「Discussion」** One commenter highlighted a passage about a theorem in W2F that can be vacuously true for some modules, illustrating why proof assumptions deserve scrutiny. Other commenters said the compiler supports only Wasm 1.0 and that they could not find released code.

**Tags**: `#WebAssembly`, `#formal verification`, `#compilers`, `#trusted computing`

---

<a id="item-tech-news-10"></a>
### [Xiaomi-Robotics-2 drives robots through 20-hour factory run](https://t.cj.sina.com.cn/articles/view/5953466493/162dab07d06101j00g) ⭐️ 7.0/10

Xiaomi has released Xiaomi-Robotics-2, an embodied AI model for controlling robots. The company says it powered two robots that autonomously folded 3,294 material bins over 20 continuous hours at a Xiaomi car factory. Xiaomi also reports 78.1% average task progress and a 54.2% success rate across 48 open tasks, though the results lack independent verification. It says the model matched its predecessor’s performance using one-fifth of the fine-tuning data, and plans to open-source it and offer an API.

telegram · zaihuapd · Dec 30, 11:40

**「Background」** Horizon’s December 3 digest reported that Xiaomi had tested its earlier Xiaomi-Robotics-1 model with training data produced by Xiaomi-Robotics-U1. Xiaomi claimed improved performance on five tasks in unfamiliar environments, but that result also lacked independent verification.

<details><summary>References</summary>
<ul>
<li><a href="https://card.weibo.com/article/m/show/id/2309405371737000247323">2026-12-03 — 小米發布多視角生成與編輯模型 Xiaomi-Robotics-U1</a></li>

</ul>
</details>

**Tags**: `#具身智能`, `#机器人`, `#工业自动化`, `#小米`

---
{% endraw %}
