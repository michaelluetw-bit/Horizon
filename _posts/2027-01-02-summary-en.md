---
layout: default
title: "Horizon Summary: 2027-01-02 (EN)"
date: 2027-01-02
lang: en
---

{% raw %}
> From 30 items, 10 important content pieces were selected

---

**Technology News**
1. [Anthropic mistakenly shared Claude titles and location data with Sift](#item-tech-news-1) ⭐️ 8.0/10
2. [OoOpsie visualizes CPU instruction execution](#item-tech-news-2) ⭐️ 7.0/10
3. [unkernel runs a Linux kernel compiled to WebAssembly](#item-tech-news-3) ⭐️ 7.0/10
4. [Travis CI customer reports online platform will shut down](#item-tech-news-4) ⭐️ 7.0/10
5. [Grok 5 enters beta as River releases River-1-Base](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI reportedly lost $13.5 billion in third quarter, targets 2027 IPO](#item-tech-news-6) ⭐️ 7.0/10
7. [Tesla Demonstrates Optimus Gen 3 Playing Soccer and Lifting a Sofa](#item-tech-news-7) ⭐️ 7.0/10
8. [MinerU converts documents into Markdown and JSON](#item-tech-news-8) ⭐️ 6.0/10
9. [TRELLIS.3 Draws Discussion of AI-Generated 3D Assets](#item-tech-news-9) ⭐️ 6.0/10
10. [Is Software Demand the Bottleneck?](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Anthropic mistakenly shared Claude titles and location data with Sift](https://x.com/AnthropicAI/status/2138823726552809906) ⭐️ 8.0/10

Anthropic says it unintentionally sent Claude chat, project and Artifact titles to fraud-prevention vendor Sift, along with mobile location data in some cases. The affected services include Claude Code and Claude’s web and desktop apps; the web and desktop exposure ran from June 2024 to December 2026, while the Claude API was not affected. Anthropic says it is fixing the issue and working with Sift to delete the data; Sift says it will not use the titles to train models. CTO Rahul Patil apologized and promised a review of vendors and data collection practices, with findings to be published.

telegram · zaihuapd · Jan 1, 03:23

**「Background」** Anthropic uses Sift to detect fake accounts and fraud. The disclosure came days after Anthropic removed a fingerprinting module from Claude Desktop, according to The Hacker News.

**「What users should do」** Claude mobile users need to update to version 1.260709 or later.

<details><summary>References</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider">Chat titles and location data erroneously shared with our fraud...</a></li>
<li><a href="https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html">Anthropic Admits Sharing Claude Chat Titles With Fraud Detection...</a></li>

</ul>
</details>

**Tags**: `#Anthropic`, `#Claude`, `#数据隐私`, `#第三方供应商`

---

<a id="item-tech-news-2"></a>
### [OoOpsie visualizes CPU instruction execution](https://ooopsie.dev/#program=sum-array) ⭐️ 7.0/10

OoOpsie is a new project attributed to Matt Godbolt that appears to visualize CPU instruction execution. The supplied item does not establish which processors or features it supports.

hackernews · gidellav · Jan 1, 18:32 · [Discussion](https://news.ycombinator.com/item?id=51150192)

**「Background」** OoOpsie is described as a browser-based simulator of out-of-order execution, in which a CPU can execute instructions in a different order from their program sequence when dependencies allow. Godbolt is also known for Compiler Explorer.

**「Community discussion」** One commenter suggested llvm-mca as a command-line way to obtain similar information. Another criticized OoOpsie’s interface as crowded with information and controls.

<details><summary>References</summary>
<ul>
<li><a href="https://legit.show/s/ooopsie-dev">OoOpsie — OoOpsie is a browser-based simulator that shows how ...</a></li>

</ul>
</details>

**Tags**: `#CPU architecture`, `#performance analysis`, `#developer tools`, `#instruction execution`

---

<a id="item-tech-news-3"></a>
### [unkernel runs a Linux kernel compiled to WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa’s unkernel compiles the Linux kernel to WebAssembly and handles system calls through that kernel rather than emulating a full computer. Simon Willison reports that it works in a browser and notes its potential for server-side sandboxing, though the source provides no security assessment or performance benchmarks.

rss · Simon Willison · Dec 31, 23:47

**「How it works」** The project says AArch64 user programs run on kwemu, a CPU emulator linked into the kernel, which uses the kernel’s own page tables for memory management.

**「Who can use it」** Rust and Python developers can try Linux 7.x micro-VMs through unkernel-rs, which uses Wasmtime. The computerplease project also uses unkernel to run Linux machines inside Cloudflare Durable Objects.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/pithings/unkernel">GitHub - pithings / unkernel : A real Linux kernel , compiled to...</a></li>

</ul>
</details>

**Tags**: `#WebAssembly`, `#Linux`, `#Sandboxing`, `#Open Source`

---

<a id="item-tech-news-4"></a>
### [Travis CI customer reports online platform will shut down](https://news.ycombinator.com/item?id=51150413) ⭐️ 7.0/10

A Travis CI customer says they received notice that the online CI/CD platform will no longer be available after June 30, 2027. The quoted notice says service will continue normally until then and attributes the decision to a changed competitive landscape.

hackernews · smsm42 · Jan 1, 18:48

**「Background」** CI/CD platforms help development teams automate tasks such as building, testing and delivering software as code changes.

**「Impact」** Teams relying on the online platform will need to plan a migration to avoid disruption after the stated deadline.

**「Community discussion」** Commenters recalled Travis CI’s role in their early open-source workflows. One former user particularly praised its interface, caching and alerts.

**Tags**: `#Travis CI`, `#CI/CD`, `#Developer Tools`, `#Service Shutdown`

---

<a id="item-tech-news-5"></a>
### [Grok 5 enters beta as River releases River-1-Base](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

SpaceX Super Intelligence announced Grok 5, a 1.8-trillion-parameter model trained on 220,000 NVIDIA GPUs over 11 days; beta access requires an application. The company claims it exceeds all publicly available models on its SpaceX and Tesla engineering benchmarks, while Artificial Analysis scores it at 60, equal to Gemini 4 Neon and behind the best OpenAI and Anthropic models. Grok 5 API pricing is half off during the beta, with standard rates of $2 per million input tokens, $6 per million output tokens and $0.20 per million cached tokens. Separately, River released River-1-Base, an open-weight model with 2.66 trillion parameters, 52.8 billion active parameters and a one-million-token context window.

rss · Simon Willison · Dec 31, 23:33

**「Background」** Horizon’s September 22 digest reported the release of Grok 4.7, which had 40% more parameters than Grok 4.6 at unchanged pricing. According to Artificial Analysis, Grok 5’s score is 25 points higher than Grok 4.7’s.

**「What it means for users」** River-1-Base’s weights occupy 5.32 TB on Hugging Face, a substantial storage requirement for users hosting the model. Its license also requires downstream models to include “River” in their names.

<details><summary>References</summary>
<ul>
<li><a href="https://x.ai/news/grok-4-7">2026-09-22 — Grok 4.7</a></li>

</ul>
</details>

**Tags**: `#Grok 5`, `#large language models`, `#AI benchmarks`, `#SpaceX`

---

<a id="item-tech-news-6"></a>
### [OpenAI reportedly lost $13.5 billion in third quarter, targets 2027 IPO](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 7.0/10

OpenAI recorded a $13.5 billion operating loss on roughly $10 billion in revenue in the third quarter of 2026, according to a report citing the Financial Times. The loss included stock-based compensation, and the figures have not been confirmed by audited filings. The company reportedly still plans to go public in the first half of 2027.

telegram · zaihuapd · Jan 1, 04:56

**「IPO context」** OpenAI confidentially filed IPO paperwork in June 2026, according to reports; its proposed listing timetable remains unconfirmed. Stock-based compensation is an accounting expense, so the reported operating loss is not the same as cash burned.

<details><summary>References</summary>
<ul>
<li><a href="https://www.breitbart.com/tech/2026/12/28/ai-wars-openai-faces-2027-crunch-to-outpace-anthropic-and-justify-trillion-dollar-ipo/">AI Wars: OpenAI Faces 2027 Crunch to Outpace Anthropic and Justify...</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#人工智能行业`, `#企业财务`, `#IPO`

---

<a id="item-tech-news-7"></a>
### [Tesla Demonstrates Optimus Gen 3 Playing Soccer and Lifting a Sofa](https://x.com/Tesla/status/2138675713834365309) ⭐️ 7.0/10

Tesla has publicly demonstrated its third-generation Optimus humanoid robot playing one-on-one soccer and helping lift a three-seat sofa. The company says the actions were autonomous, using onboard cameras and local AI computing without remote human control; that claim has not been independently verified in the supplied material. Elon Musk expects deliveries to external business customers to begin by the end of 2027.

telegram · zaihuapd · Jan 1, 05:58

**「Background」** Early production began at Tesla’s Fremont, California, factory in October 2026. The robot is not yet on sale, and Tesla has not announced a price.

**Tags**: `#humanoid robotics`, `#Tesla Optimus`, `#embodied AI`, `#robot autonomy`

---

<a id="item-tech-news-8"></a>
### [MinerU converts documents into Markdown and JSON](https://github.com/opendatalab/MinerU) ⭐️ 6.0/10

MinerU, featured on GitHub Trending, converts documents and scanned images into Markdown or structured JSON for AI workflows. The project describes support for PDF, Office and other document formats, with extraction of text, tables, formulas and figures. The supplied description does not identify a new release or provide benchmarks.

rss · GitHub Trending - Daily · Jan 1, 07:54

**「Background」** Optical character recognition \(OCR\) converts text in scanned pages and images into machine-readable text. MinerU also offers a Python SDK and HTTP API for integrating document conversion into applications.

<details><summary>References</summary>
<ul>
<li><a href="https://opendatalab.github.io/MinerU/">MinerU - MinerU - opendatalab.github.io</a></li>

</ul>
</details>

**Tags**: `#document parsing`, `#OCR`, `#LLM workflows`, `#open source`

---

<a id="item-tech-news-9"></a>
### [TRELLIS.3 Draws Discussion of AI-Generated 3D Assets](https://microsoft.github.io/TRELLIS.3/) ⭐️ 6.0/10

Microsoft’s TRELLIS.3 project drew discussion about using generative AI for 3D assets, though the supplied source provides no technical specifications or performance results. One commenter reported that model weights were not yet available; that claim is not independently verified in the supplied material.

hackernews · lasajar · Jan 1, 17:06 · [Discussion](https://news.ycombinator.com/item?id=51148915)

**「Background」** The earlier TRELLIS project used a structured 3D representation that could be decoded into formats including meshes. The TRELLIS.3 repository says it provides inference code for shape generation, which is separate from the model weights.

**「Community discussion」** One commenter described using TRELLIS 2 in a multi-step workflow to create and animate player skins, while another cautioned that generated models often need further work to become game-ready, including reducing polygon counts. A different commenter reported generating and 3D-printing personalized napkin holders.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/microsoft/TRELLIS.3">GitHub - microsoft / TRELLIS . 3 · GitHub</a></li>
<li><a href="https://microsoft.github.io/TRELLIS/">TRELLIS : Structured 3 D Latents for Scalable and Versatile...</a></li>

</ul>
</details>

**Tags**: `#3D generation`, `#generative AI`, `#game development`, `#3D printing`

---

<a id="item-tech-news-10"></a>
### [Is Software Demand the Bottleneck?](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/) ⭐️ 6.0/10

A Codemanship article asks whether demand, rather than the capacity to produce software, is the limiting factor. The full article was not supplied, so its evidence and conclusions cannot be assessed here.

hackernews · lokicik · Jan 1, 15:43 · [Discussion](https://news.ycombinator.com/item?id=51147917)

**「Background」** The article contrasts its question with the assumption that cheaper, faster software development would satisfy unmet demand. It argues that faster code generation cannot create demand on its own.

**「Discussion」** One commenter said business decisions, rather than technology, had been the bottleneck throughout their career. Another reported that some coworkers declined to install a consumer app alpha because their phones were full, while a third argued that demand remains for software tailored to individual needs.

<details><summary>References</summary>
<ul>
<li><a href="https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/">What If The Bottleneck Is Software Demand, Not Supply?</a></li>
<li>What If The Bottleneck Is Software Demand, Not Supply? – Codemanship&#x27;s Blog</li>

</ul>
</details>

**Tags**: `#software economics`, `#AI-assisted development`, `#software demand`, `#mobile apps`

---
{% endraw %}
