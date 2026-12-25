---
layout: default
title: "Horizon Summary: 2026-12-26 (EN)"
date: 2026-12-26
lang: en
---

{% raw %}
> From 39 items, 10 important content pieces were selected

---

**Technology News**
1. [vLLM 0.36.0 expands model and KV-cache support](#item-tech-news-1) ⭐️ 8.0/10
2. [ZeroTier reports unauthorized access, advises users to rebuild networks](#item-tech-news-2) ⭐️ 8.0/10
3. [Google reports backdoor in Debian anacron packages](#item-tech-news-3) ⭐️ 8.0/10
4. [Used Nvidia AI chips pile up amid tighter US export controls](#item-tech-news-4) ⭐️ 7.0/10
5. [Goldman Sachs forecasts higher computer and phone prices through 2027](#item-tech-news-5) ⭐️ 7.0/10
6. [Japan Digital Agency reports possible exposure of 300,000 people’s data](#item-tech-news-6) ⭐️ 7.0/10
7. [Eight AI developers pledge external safety assessments by year-end](#item-tech-news-7) ⭐️ 7.0/10
8. [Freenet 1.0 announced](#item-tech-news-8) ⭐️ 6.0/10
9. [Claude users question whether training opt-outs cover RL environments](#item-tech-news-9) ⭐️ 6.0/10
10. [The Grug Brained Developer on Software Complexity](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [vLLM 0.36.0 expands model and KV-cache support](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.0/10

vLLM 0.36.0 adds support for models including Qwen4 MoE across NVIDIA, AMD ROCm and Intel XPU, as well as Molmo3 and Cohere Transcribe 2.0. It adds native FP8 KV-cache attention on NVIDIA Hopper SM90 through FlashAttention 4, an Intel XPU attention backend, and Anthropic messages endpoints in the Rust frontend. The release notes report 11.8–12.0% higher end-to-end throughput for GLM-5.3-Flash specialized decoding on Hopper; the supplied notes do not independently verify that result.

github · khluu · Dec 25, 10:21

**「Background」** KV caching stores attention keys and values for reuse during inference. Horizon’s November 17 digest reported that vLLM 0.34.0 enabled extensible KV caching by default on CUDA and ROCm; the new release adds extensible KV-cache support for Intel XPU.

**「For users」** The default PyPI package targets CUDA 13.2; ROCm 10.1 and XPU users have separate wheel indexes, and platform-specific Docker images are available. The release also fast-fails when expert parallel load balancing and LoRA are combined.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/vllm-project/vllm/releases/tag/v0.34.0">2026-11-17 — vLLM 0.34.0 adds models and changes cache defaults</a></li>

</ul>
</details>

**Tags**: `#vLLM`, `#LLM inference`, `#model support`, `#KV cache`, `#GPU acceleration`

---

<a id="item-tech-news-2"></a>
### [ZeroTier reports unauthorized access, advises users to rebuild networks](https://status.zerotier.com/posts/details/PEAUZTB) ⭐️ 8.0/10

ZeroTier says it discovered unauthorized access to its systems on December 21, 2026, and initially identified the access window as December 18–22. The incident involved its internal network, databases and limited billing data; code repositories may also have been affected. The company cannot confirm whether hosted controller keys were accessed and says it has no evidence that network configurations were altered.

telegram · zaihuapd · Dec 25, 04:13

**「Why controller keys matter」** ZeroTier says access to its hosted controller keys could allow an attacker to alter users’ network configurations.

**「What users should do」** ZeroTier recommends that users create new networks, migrate their devices, reset multi-factor authentication and watch for unusual account activity.

**Tags**: `#ZeroTier`, `#安全事件`, `#网络安全`, `#身份认证`

---

<a id="item-tech-news-3"></a>
### [Google reports backdoor in Debian anacron packages](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 8.0/10

Google’s security team reported finding a backdoor in Debian anacron versions 2.3-46 through 2.3-53 that can run a specific 4 KB payload with root privileges. The team said the backdoor was hidden in a bug-fix change dating to December 2025, verified it locally, and notified Debian on December 23. The payload’s contents and broader impact remain unknown.

telegram · zaihuapd · Dec 25, 04:40

**「How anacron is used」** Anacron runs periodic tasks and can run jobs that were missed while a machine was off.

**「Affected users」** Users and administrators should check their installed anacron version and consult their distribution’s security advisories. The NVD also lists Ubuntu 26.10’s 2.3-50ubuntu1 package as affected.

**「Community discussion」** Commenters debated whether maintainers should have questioned the patch more closely. One argued that a secret-leak scanner could have flagged a suspicious high-entropy string, while another called for stronger security checks before changes are merged.

<details><summary>References</summary>
<ul>
<li>NVD-CVE-2026-159651 - NIST</li>

</ul>
</details>

**Tags**: `#Debian`, `#anacron`, `#supply-chain security`, `#backdoors`, `#Linux`

---

<a id="item-tech-news-4"></a>
### [Used Nvidia AI chips pile up amid tighter US export controls](https://www.tomshardware.com/pc-components/gpus/nvidia-ai-chips-hit-glut-in-the-wake-of-fresh-us-government-restrictions-used-market-shocked-with-fewer-customers-to-buy-servers) ⭐️ 7.0/10

Some used Nvidia AI chips are accumulating after the US tightened exports to China and Congress passed a new control bill, according to the report. Some resellers cannot legally export their chips, and GPU Mart founder Jack Duhamel described the market as facing a “supply shock.” Institutional investors and pension funds hold billions of dollars in debt backed by GPUs, although analysts reportedly expect limited spillover; the used-chip market is estimated at about $1 billion a year. The report does not specify the affected chip models, the size of the glut or the details of the new legislation.

telegram · zaihuapd · Dec 25, 02:17

**「Background」** Cancelled Nvidia chip orders have also contributed to the secondhand GPU glut, according to The Guardian.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theguardian.com/technology/2026/dec/23/cancelled-nvidia-orders-spark-glut-in-secondhand-ai-chip-market">Cancelled Nvidia orders spark glut in secondhand AI chip ...</a></li>

</ul>
</details>

**Tags**: `#AI 芯片`, `#出口管制`, `#英伟达`, `#二手 GPU 市场`, `#科技金融`

---

<a id="item-tech-news-5"></a>
### [Goldman Sachs forecasts higher computer and phone prices through 2027](https://www.businessinsider.com/goldman-sachs-ai-inflation-computers-smartphones-prices-2026-12) ⭐️ 7.0/10

Goldman Sachs expects demand for memory from AI data centers to push computer prices up about 10% and smartphone prices up about 5% by the end of 2027. The bank also forecasts that AI-related costs will add roughly 0.15 percentage points to US personal consumption expenditures inflation over the next year. For 2028, it expects computer prices to fall by up to 3% but remain above current levels, while phone prices may hold steady or rise slightly.

telegram · zaihuapd · Dec 25, 06:03

**「Background」** Memory chips are used in both data centers and consumer electronics. The report says surging AI data-center demand helped drive memory prices up about 300% in 2026, raising costs for device makers.

**Tags**: `#AI 基础设施`, `#内存芯片`, `#消费电子`, `#硬件价格`

---

<a id="item-tech-news-6"></a>
### [Japan Digital Agency reports possible exposure of 300,000 people’s data](https://www.digital.go.jp/press/20261225_01) ⭐️ 7.0/10

Japan’s Digital Agency says unauthorized access to two government services may have exposed the personal information of about 300,000 people. The potentially exposed data includes names and addresses, personal identification numbers for about 9,000 people, and account numbers for about 11,000. The agency detected the anomaly and suspended the services on December 19; it aims to restore them as early as possible in January. No secondary harm has been confirmed, and the figures may change as the investigation continues.

telegram · zaihuapd · Dec 25, 09:10

**「The affected services」** The affected systems are Mynaportal’s electronic application service and a one-stop service for establishing companies.

**Tags**: `#网络安全`, `#数据泄露`, `#电子政务`, `#日本数字厅`

---

<a id="item-tech-news-7"></a>
### [Eight AI developers pledge external safety assessments by year-end](https://www.siliconreport.com/trump-asked-frontier-model-forum-to-hire-lawyers-the-information-reports) ⭐️ 7.0/10

Eight AI developers, including OpenAI, Google, Meta and Nvidia, have committed to external assessments of their safety controls by December 31, according to the source. The Frontier Model Forum’s update did not specify penalties for missing the deadline. The agreement is voluntary, and The Information reports that the Trump administration also asked the forum to hire outside lawyers to coordinate compliance.

telegram · zaihuapd · Dec 25, 16:00

**「Background」** Horizon’s October 1 digest reported that six companies had signed a morally binding AI safety agreement calling for external audits and independent board oversight. A separate account of the latest update describes the December 31 deadline as a commitment to have an outside assessor lined up, rather than to complete an assessment.

<details><summary>References</summary>
<ul>
<li><a href="https://casrai.org/news/frontier-model-forum-accord-external-assessors-december-31-2026">AI Firms Set Dec. 31 Date for Safety Assessors — CASRAI</a></li>
<li><a href="https://www.zaobao.com.sg/news/world/story20260930-9758185">2026-10-01 — 特朗普与六大科技巨头签署 AI 安全协议</a></li>

</ul>
</details>

**Tags**: `#AI 安全`, `#外部评估`, `#AI 治理`, `#科技政策`

---

<a id="item-tech-news-8"></a>
### [Freenet 1.0 announced](https://freenet.org/about/news/freenet-1-0/) ⭐️ 6.0/10

Freenet 1.0 has been announced for the decentralized platform. The supplied material does not describe what changed in this release or specify its availability or compatibility.

hackernews · theanonymousone · Dec 25, 18:01 · [Discussion](https://news.ycombinator.com/item?id=51052051)

**「Background」** A commenter notes that today’s Freenet was previously called Locutus and is distinct from the older Freenet project, which is now called Hyphanet.

**「Community discussion」** One commenter welcomed Freenet’s use of WebAssembly but argued that platform-specific interfaces make toolchain support difficult. Another argued that strong anonymity is essential to Freenet’s value; the supplied material does not establish what anonymity protections the release provides.

**Tags**: `#Freenet`, `#decentralized systems`, `#WebAssembly`, `#anonymity`

---

<a id="item-tech-news-9"></a>
### [Claude users question whether training opt-outs cover RL environments](https://news.ycombinator.com/item?id=51050528) ⭐️ 6.0/10

A Hacker News post asks whether Anthropic can use opted-out Claude inputs and outputs to build reinforcement-learning environments for similar problems. The author points to privacy-policy language allowing service improvement and research excluding model training, alongside a separate model-training opt-out. The post offers no evidence that Anthropic uses opted-out traces this way, and the discussion provides no definitive answer.

hackernews · dmitriisn · Dec 25, 15:34

**「Background」** Reinforcement learning trains models using environments in which they perform tasks. Anthropic says it trains models with reinforcement learning across a diverse distribution of environments.

**「Community discussion」** One commenter asserted that opted-out data is not used to solve similar problems, but supplied no evidence for that claim. Another questioned the post’s suggestion that subscription plans are subsidized, saying comparisons with API pricing alone do not establish it.

<details><summary>References</summary>
<ul>
<li><a href="https://alignment.anthropic.com/training/interventions/">Anthropic’s alignment training interventions | Anthropic Alignment Blog</a></li>

</ul>
</details>

**Tags**: `#Anthropic`, `#AI privacy`, `#Reinforcement learning`, `#Data governance`

---

<a id="item-tech-news-10"></a>
### [The Grug Brained Developer on Software Complexity](https://grugbrain.dev/) ⭐️ 6.0/10

The Grug Brained Developer is a 2022 programming essay that advocates simpler software development. Its focus on complexity and maintainability has prompted renewed discussion about when abstraction helps or hinders those goals.

hackernews · tosh · Dec 25, 13:35 · [Discussion](https://news.ycombinator.com/item?id=51049398)

**「Background」** The essay presents programming lessons through the humorous persona of Grug, a developer drawing on years of experience and mistakes.

**「Community discussion」** One commenter encourages developers to write simple, explicit code for the people who will maintain it years later. Another argues that layers of individually simple changes can also produce spaghetti code, and that too little abstraction or architecture can be the problem.

<details><summary>References</summary>
<ul>
<li><a href="https://grugbrain.dev/">The Grug Brained Developer</a></li>

</ul>
</details>

**Tags**: `#software engineering`, `#code maintainability`, `#software complexity`, `#software architecture`

---
{% endraw %}
