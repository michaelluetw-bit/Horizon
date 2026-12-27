---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 35 items, 10 important content pieces were selected

---

**Technology News**
1. [SK hynix starts HBM4E mass production early with 32 GB version](#item-tech-news-1) ⭐️ 8.0/10
2. [JSON Huang: A GPU JSON Parsing Algorithm](#item-tech-news-2) ⭐️ 7.0/10
3. [Reported SHA-512 collision attack targets reduced-step version](#item-tech-news-3) ⭐️ 7.0/10
4. [Xiaohongshu Releases redminitool CLI for AI Agents](#item-tech-news-4) ⭐️ 7.0/10
5. [Nvidia AI Chips’ Share of Global EUV Capacity Reaches Estimated 6–9%](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI Claims AI Proved Stronger Form of BSD Conjecture](#item-tech-news-6) ⭐️ 7.0/10
7. [Google DeepMind Begins Gemini Cryptanalysis Safeguards](#item-tech-news-7) ⭐️ 7.0/10
8. [Publishing Git repositories with a static site generator](#item-tech-news-8) ⭐️ 6.0/10
9. [Agent Reach connects AI agents to content platforms](#item-tech-news-9) ⭐️ 6.0/10
10. [Asahi Linux publishes Linux 7.4 progress report](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [SK hynix starts HBM4E mass production early with 32 GB version](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK hynix says it has begun mass-producing HBM4E ahead of schedule, starting with an eight-layer, 32 GB version. The company says the memory delivers more than 16 Gbps per pin and over 20% better energy efficiency than HBM4. It uses sixth-generation 10-nanometer-class DRAM, a 12-nanometer base die and Advanced MR-MUF packaging.

telegram · zaihuapd · Dec 27, 06:06

**「Background」** HBM is stacked DRAM used in AI hardware. SK hynix began sampling a 12-layer, 48 GB HBM4E version in June.

**Tags**: `#HBM4E`, `#AI 硬件`, `#存储芯片`, `#半导体制造`

---

<a id="item-tech-news-2"></a>
### [JSON Huang: A GPU JSON Parsing Algorithm](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

JSON Huang presents an algorithm for parsing JSON on GPUs. Its author says they are working to improve its throughput and energy efficiency against simdjson, but the supplied material includes no benchmark results.

hackernews · matthewmatthew · Dec 27, 16:51 · [Discussion](https://news.ycombinator.com/item?id=51075712)

**「Background」** JSON parsing turns structured text into data that programs can use; GPU approaches seek to perform parts of that work in parallel.

**「Community discussion」** One commenter argued that GPU overhead may outweigh gains for small documents and called for measurements that include data transfers. Another reported using GPU JSON parsing in their database engine and said StringZilla v6 has CPU and GPU backends.

**Tags**: `#JSON parsing`, `#GPU computing`, `#parallel algorithms`, `#performance benchmarking`

---

<a id="item-tech-news-3"></a>
### [Reported SHA-512 collision attack targets reduced-step version](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

A new paper reports collision attacks on SHA-512, with commenters describing a practical collision for a reduced 38-step version. Full SHA-512 has 80 steps; the supplied evidence does not indicate that the full algorithm has been broken. The paper’s source content was not available for review.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background」** SHA-512 is a member of the SHA-2 family of hash functions. A collision occurs when two different inputs produce the same hash value.

**「Community discussion」** One commenter said the reported cost of finding a 38-step collision had fallen from 2^99 to 2^53.58, or roughly 1,479 V100-hours, over the past year. That comparison was not independently verified from the available paper.

<details><summary>References</summary>
<ul>
<li>New Collision Attacks on SHA-512</li>

</ul>
</details>

**Tags**: `#SHA-512`, `#cryptography`, `#hash functions`, `#security research`

---

<a id="item-tech-news-4"></a>
### [Xiaohongshu Releases redminitool CLI for AI Agents](https://miniapp-sandbox.xiaohongshu.com/minitool/guide/docs/agent-setup) ⭐️ 7.0/10

Xiaohongshu has released redminitool CLI v0.2.2 with an open-source Skill and MCP Server for developing and submitting mini tools, according to the source. The CLI supports QR-code login, a local emulator, device previews and package submission, but not in-platform search or note scraping. The source says built-in model APIs, including DeepSeek, require no API key and incur no developer token charges, though access remains limited to an invite-only beta whitelist.

telegram · zaihuapd · Dec 27, 02:23

**「How setup works」** Xiaohongshu’s developer documentation directs users to install or reuse the MiniTool CLI in their project, then run redminitool setup to install and check the associated Agent Skill.

**「Publishing consideration」** Developers must choose carefully between free and paid modes: the source says the choice cannot be changed after the mini tool goes live. Individually verified accounts can apply to enable paid features and tips.

<details><summary>References</summary>
<ul>
<li><a href="https://miniapp-sandbox.xiaohongshu.com/minitool/guide/docs/agent-setup.md">miniapp-sandbox.xiaohongshu.com</a></li>

</ul>
</details>

**Tags**: `#小红书`, `#AI Agent`, `#开发者工具`, `#MCP`, `#小程序`

---

<a id="item-tech-news-5"></a>
### [Nvidia AI Chips’ Share of Global EUV Capacity Reaches Estimated 6–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI estimates that Nvidia’s AI chips use 6–9% of global extreme ultraviolet \(EUV\) lithography capacity, up from about 1% in 2023. The supplied material does not describe the estimate’s methodology, making its reliability difficult to assess.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「Background」** EUV lithography is a manufacturing process used to pattern advanced semiconductor chips.

**「Community discussion」** One commenter argued that reliance on a single Dutch EUV equipment supplier creates a potential supply-chain vulnerability.

**Tags**: `#AI hardware`, `#EUV lithography`, `#semiconductor manufacturing`, `#Nvidia`, `#supply chains`

---

<a id="item-tech-news-6"></a>
### [OpenAI Claims AI Proved Stronger Form of BSD Conjecture](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI says its internal AI has proved a stronger form of the Birch and Swinnerton-Dyer \(BSD\) conjecture and published the result on GitHub. Both the new proof and an earlier proof of a weaker form remain subject to independent review. OpenAI also says the model developed two new mathematical theories in the process, one spanning four accompanying papers.

telegram · zaihuapd · Dec 27, 13:53

**「Background」** The BSD conjecture is one of the seven Millennium Prize Problems. OpenAI’s claimed proof of a weaker form was announced on December 19, six days before the newer claim.

**Tags**: `#人工智能`, `#数学研究`, `#BSD猜想`, `#自动定理证明`

---

<a id="item-tech-news-7"></a>
### [Google DeepMind Begins Gemini Cryptanalysis Safeguards](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 7.0/10

Google DeepMind has begun deploying cryptanalysis safeguards for its latest Gemini models, Carbon and Neon, and plans to update its generative AI prohibited-use policy to bar using the models to weaken widely used encryption schemes. The company says developers can still use Gemini for tasks such as migrating code to post-quantum cryptography and conducting security reviews, while teaching and mathematical proof generation remain available.

telegram · zaihuapd · Dec 27, 16:20

**「Background」** Cryptanalysis examines cryptographic systems for weaknesses, while post-quantum cryptography aims to protect information against attacks using future quantum computers.

**「Impact」** DeepMind expects the safeguards to affect only a small number of specific requests but acknowledges that some may be wrongly refused. It says it is working to reduce false positives.

**Tags**: `#Google DeepMind`, `#Gemini`, `#AI 安全`, `#密码分析防护`, `#后量子密码学`

---

<a id="item-tech-news-8"></a>
### [Publishing Git repositories with a static site generator](https://simonwillison.net/2026/Dec/27/git-repos-static/) ⭐️ 6.0/10

Alex Chan moved their public projects from GitHub to their own static hosting, Simon Willison reports. The setup uses Git’s HTTP “dumb protocol” to serve read-only copies of the repositories as static files.

rss · Simon Willison · Dec 27, 12:25

**「How it works」** Git’s dumb protocol allows a server to provide the repository’s .git directory without running Git-specific server code.

<details><summary>References</summary>
<ul>
<li>Publishing Git repos with a static site generator – alexwlchan</li>

</ul>
</details>

**Tags**: `#Git`, `#static hosting`, `#open source`, `#self-hosting`

---

<a id="item-tech-news-9"></a>
### [Agent Reach connects AI agents to content platforms](https://github.com/Panniantong/Agent-Reach) ⭐️ 6.0/10

Agent Reach is an open-source CLI that claims to let AI agents read and search platforms including YouTube, Reddit, GitHub, Bilibili and Xiaohongshu without API fees. The free local version requires Python 3.10 or later and is intended for agents such as Claude Code, Codex and Cursor. A separately hosted cloud version is also available and charges per successful call.

rss · GitHub Trending - Daily · Dec 27, 10:52

**「Background」** The project targets content that general web search may not surface well, such as login-restricted posts and comments, video subtitles and full forum discussions.

**「What users need to know」** Local users may need to log in to platform accounts themselves. For supported ChatGPT or Claude web and app clients, the cloud service can be added as a remote MCP connector with OAuth authorization; successful calls are billed.

**Tags**: `#AI agents`, `#CLI tools`, `#open source`, `#web access`

---

<a id="item-tech-news-10"></a>
### [Asahi Linux publishes Linux 7.4 progress report](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 6.0/10

Asahi Linux has published a progress report for Linux 7.4. The available material does not identify specific Asahi changes included in the release or which hardware they affect.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**「Background」** Asahi Linux works on Linux support for Apple Silicon hardware. Its report says Linux 7.4 has been released and that the project continued posting patches to kernel mailing lists during the development cycle.

**「Community discussion」** Commenters praised the report’s detailed discussion of Apple trackpad haptics and the reverse engineering described in a section on sample rates. One user also asked where to follow graphics progress since Asahi announced conformant OpenGL 4.6 on M1 and M2.

<details><summary>References</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>

</ul>
</details>

**Tags**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware reverse engineering`

---
{% endraw %}
