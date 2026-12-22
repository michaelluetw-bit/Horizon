---
layout: default
title: "Horizon Summary: 2026-12-23 (EN)"
date: 2026-12-23
lang: en
---

{% raw %}
> From 34 items, 10 important content pieces were selected

---

**Technology News**
1. [Git 2.98 Prepares for Planned 3.0 Release](#item-tech-news-1) ⭐️ 8.0/10
2. [Samba fixes critical anonymous memory disclosure vulnerability](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenWrt 25.12.7 Fixes Unauthenticated uhttpd Vulnerability](#item-tech-news-3) ⭐️ 8.0/10
4. [SGLang 1.0.1 adds models and changes container layout](#item-tech-news-4) ⭐️ 7.0/10
5. [Claude Opus 5.6 Data Retention Policy Raises Questions](#item-tech-news-5) ⭐️ 7.0/10
6. [Aurora Silicon announces Linux beta for Apple Silicon](#item-tech-news-6) ⭐️ 7.0/10
7. [Claude user reports XSS audit blocked without Defense Access](#item-tech-news-7) ⭐️ 7.0/10
8. [Claude Opus 5.6 leads Artificial Analysis benchmark](#item-tech-news-8) ⭐️ 7.0/10
9. [OpenAI releases GPT-6.2 Cyber and reports Chrome benchmark result](#item-tech-news-9) ⭐️ 7.0/10
10. [Moonshot AI announces Kimi K3.2 Flash](#item-tech-news-10) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Git 2.98 Prepares for Planned 3.0 Release](https://blog.github.com/open-source/git/highlights-from-git-2-98/) ⭐️ 8.0/10

Git 2.98 improves push performance for large repositories and performance for repositories that share objects through alternates, according to the release report. The version contains 707 non-merge commits and adds a squash subcommand to git history. The jump from 2.56.1 to 2.98 signals a planned Git 3.0 release after 2.99: new repositories would default to SHA-256 and reftable, and builds from source would require Rust; no release date has been announced.

telegram · zaihuapd · Dec 22, 05:53

**「Background」** Git alternates allow repositories to share objects. Horizon’s October 2 digest previously covered a blog post criticizing the planned Git 3.0 SHA-256 default and reported expert rebuttals.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.gitbutler.com/git-3-sha-256">2026-10-02 — Git 3.0&#x27;s upcoming SHA-256 default will be a costly mistake</a></li>

</ul>
</details>

**Tags**: `#Git`, `#version control`, `#repository performance`, `#Rust`, `#SHA-256`

---

<a id="item-tech-news-2"></a>
### [Samba fixes critical anonymous memory disclosure vulnerability](https://www.samba.org/samba/security/CVE-2026-125632.html) ⭐️ 8.0/10

Samba has released versions 4.25.4, 4.24.11 and 4.23.15 to fix CVE-2026-125632, a vulnerability affecting releases since 3.4.0. An unauthenticated attacker can read up to 8 KiB of server memory per request, potentially obtaining password hashes and taking over a domain controller. The vulnerability has a reported CVSS score of 9.8.

telegram · zaihuapd · Dec 22, 06:31

**「How older versions differ」** Before Samba 4.16.0, the svcctl service ran by default inside the smbd process serving the attacker’s connection. The same disclosure was possible, but only that process’s memory was exposed.

**「What administrators should do」** Administrators should update Samba and change relevant passwords if they suspect an attack, because patching does not invalidate already leaked credentials. Setting “restrict anonymous = 2” blocks anonymous and guest exploitation, but users with accounts can still exploit the vulnerability.

<details><summary>References</summary>
<ul>
<li><a href="https://www.samba.org/samba/security/CVE-2026-125632.html">Samba - Security Announcement Archive</a></li>
<li><a href="https://www.samba.org/samba/security/CVE-2026-125632.html">Samba - Security Announcement Archive</a></li>

</ul>
</details>

**Tags**: `#Samba`, `#安全漏洞`, `#内存泄露`, `#系统管理`

---

<a id="item-tech-news-3"></a>
### [OpenWrt 25.12.7 Fixes Unauthenticated uhttpd Vulnerability](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) ⭐️ 8.0/10

OpenWrt 25.12.7 fixes a uhttpd vulnerability that could let someone who can reach a router’s web interface execute commands as root without logging in. The project says the affected code dates to 2013 and that all versions with uhttpd-mod-ubus are affected. Root command execution has reportedly been demonstrated on only one build, and the default firewall blocks internet access to the service.

telegram · zaihuapd · Dec 22, 11:40

**「Background」** Horizon’s December 10 digest reported that OpenWrt would end security support for each major release when the next major release arrives, leaving 25.12 as the only series receiving patches at the time.

**「Impact」** The unsupported 24.10 series has no dedicated fix, so affected users should upgrade to a supported release where possible and limit access to the router’s web interface.

<details><summary>References</summary>
<ul>
<li><a href="https://www.theregister.com/security/2026/12/09/openwrt-shrinks-security-support-window-citing-its-small-and-part-time-team/5315472">2026-12-10 — OpenWrt Shortens Security Support for Major Releases</a></li>

</ul>
</details>

**Tags**: `#OpenWrt`, `#router security`, `#remote code execution`, `#uhttpd`

---

<a id="item-tech-news-4"></a>
### [SGLang 1.0.1 adds models and changes container layout](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) ⭐️ 7.0/10

SGLang 1.0.1 adds support for models including Qwen4-35B-A3B, Mistral-Large-4 and Vidu S3, spanning language, vision-language and diffusion models. A new inference option, \`--training-free-loop\`, repeats middle layers without retraining; the release reports a 7.6-point AIME 2025 gain for gpt-oss-20b at low reasoning effort, with about 40% more reasoning tokens. The release also adds online NVFP4 quantization for dense models and reports 2,256 pull requests from 485 contributors.

github · Fridge003 · Dec 22, 05:08

**「Background」** Horizon’s December 6 digest reported that SGLang 1.0 introduced stricter request validation, replaced its model gateway with sgl-router and added support for 12 models. Version 1.0.1 expands the model list further and changes deployment packaging.

**「Upgrade considerations」** The release states that SGLang 1.0.1 requires PyTorch 2.15 for CUDA 13.4 and the CUDA 13.4 PyTorch package index when installing. Docker users should also update image references: AMD releases move to \`lmsysorg/sglang-rocm\`, while NVIDIA releases remain at \`lmsysorg/sglang\`; nightly builds now use separate repositories.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/sgl-project/sglang/releases/tag/v1.0.0">2026-12-06 — SGLang 1.0 Tightens Validation and Replaces Its Router</a></li>

</ul>
</details>

**Tags**: `#SGLang`, `#AI infrastructure`, `#model support`, `#open source`

---

<a id="item-tech-news-5"></a>
### [Claude Opus 5.6 Data Retention Policy Raises Questions](https://claude.com/changelog/claude-opus-5-6-data-retention) ⭐️ 7.0/10

Anthropic’s announcement says Claude Opus 5.6 requires data retention by default. The available material does not establish how long data is retained or whether affected users can disable retention.

hackernews · borisjabes · Dec 22, 17:21 · [Discussion](https://news.ycombinator.com/item?id=51009951)

**「Background」** Zero data retention \(ZDR\) arrangements limit the retention of customer data. Anthropic advises customers with ZDR to check whether they are eligible to keep it before switching to Opus 5.6.

**「Discussion」** Commenters questioned whether “requires data retention by default” means retention is mandatory or can be switched off. One commenter argued that standard Claude plans already had a 30-day retention policy, while another said confidentiality concerns had kept them from using Claude for legal work.

<details><summary>References</summary>
<ul>
<li><a href="https://claude.com/changelog/claude-opus-5-6-data-retention">Claude Opus 5 . 6 requires data retention by... | Claude by Anthropic</a></li>

</ul>
</details>

**Tags**: `#Anthropic`, `#Claude`, `#data retention`, `#AI privacy`

---

<a id="item-tech-news-6"></a>
### [Aurora Silicon announces Linux beta for Apple Silicon](https://aurorasilicon.org/) ⭐️ 7.0/10

Aurora Silicon has announced a beta for running Linux on Apple Silicon Macs. The item describes it as supporting M1 through M6, but the supplied content does not substantiate support across all those generations or specify hardware limitations.

hackernews · jgoyvaerts · Dec 22, 13:38 · [Discussion](https://news.ycombinator.com/item?id=51006486)

**「Background」** Aurora says its Mac installer places Linux alongside macOS and offers distributions including Omarchy, Fedora and Debian. Horizon’s September 7 digest reported that the separate Asahi Linux project had announced official M3 support.

**「Community discussion」** One commenter reported good results with alpha builds on an M1 Air, M4 Air and M5 Max MacBook Pro, including working deep sleep, while noting that M3 gaming needed optimization. Another objected to Omarchy as a base and said they would wait for alternatives.

<details><summary>References</summary>
<ul>
<li><a href="https://aurorasilicon.org/docs/download/">Download | Aurora Silicon</a></li>
<li><a href="https://asahilinux.org/2026/09/m2-episode-1/">2026-09-07 — Asahi Linux on M3</a></li>

</ul>
</details>

**Tags**: `#Linux`, `#Apple Silicon`, `#ARM`, `#Operating Systems`

---

<a id="item-tech-news-7"></a>
### [Claude user reports XSS audit blocked without Defense Access](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) ⭐️ 7.0/10

A user says Claude would not finish a cross-site scripting \(XSS\) audit of their own website without “Defense Access.” The supplied account consists of a headline, with no audit transcript or official explanation of the refusal.

hackernews · hoodied · Dec 22, 06:05 · [Discussion](https://news.ycombinator.com/item?id=51002442)

**「Background」** XSS vulnerabilities can allow malicious scripts to run in visitors’ browsers. Anthropic’s Cyber Verification Program help page lists security-control attestations for Defense Access, including multifactor authentication and replacing API keys at least every seven days.

**「Community discussion」** One commenter argued that restricting security work could leave bugs in AI-generated code without AI-assisted review, though their characterization of Anthropic’s policy was speculative. Others reported restrictions affecting device-driver validation and a proposed OpenWrt Wi-Fi bug fix involving authentication.

<details><summary>References</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/14604842-cyber-verification-program">Cyber Verification Program | Claude Help Center</a></li>

</ul>
</details>

**Tags**: `#AI Safety`, `#Security Auditing`, `#Claude`, `#Developer Tools`

---

<a id="item-tech-news-8"></a>
### [Claude Opus 5.6 leads Artificial Analysis benchmark](https://simonwillison.net/2026/Dec/21/artificial-analysis/) ⭐️ 7.0/10

Anthropic has released Claude Opus 5.6 and Sonnet 5.6 at the same prices as their predecessors, according to Simon Willison. Artificial Analysis reports that Opus 5.6 at maximum effort leads its Intelligence Index with a score of 65, three points above Fable 5.2, at less than half its cost per task. It also reports that Opus 5.6 at low effort scores 59, above Opus 5.5 at maximum effort, which scored 55. The quoted benchmark report does not describe its methodology.

rss · Simon Willison · Dec 21, 23:59

**「Background」** Opus 5.5 was the first model in Anthropic’s Claude 5.5 family. Artificial Analysis reports a weighted average cost per Intelligence Index task, a measure distinct from the models’ listed prices.

**「Research restrictions」** Anthropic co-founder Sam McCandlish says the company will block research on LLM pretraining starting with its next Opus model, while its own research models will not have those limits. The source does not establish whether the restriction applies to Opus 5.6.

<details><summary>References</summary>
<ul>
<li><a href="https://www.anthropic.com/claude-opus-5-5">Introducing Claude Opus 5 .5 \ Anthropic</a></li>
<li><a href="https://artificialanalysis.ai/">AI Model &amp; API Providers Analysis | Artificial Analysis</a></li>

</ul>
</details>

**Tags**: `#anthropic`, `#large-language-models`, `#ai-benchmarks`, `#llm-pricing`

---

<a id="item-tech-news-9"></a>
### [OpenAI releases GPT-6.2 Cyber and reports Chrome benchmark result](https://x.com/OpenAI/status/2135114759423078503) ⭐️ 7.0/10

OpenAI has released GPT-6.2 Cyber, which it calls its best model for finding exploits, writing patches, and red-teaming fixes. The company reports an 82.7% Chrome arbitrary code execution rate on ExploitBench Plus, though the supplied report does not detail the test methodology or independent verification. OpenAI is also expanding the Daybreak Blue alpha for GPT-6 Astra and GPT-6.1 Sol and plans to make more models available to defenders in the new year.

telegram · zaihuapd · Dec 22, 00:46

**「Background」** Arbitrary code execution means that an attacker can cause a target system to run code of their choosing. OpenAI describes GPT-6.2 Cyber as a model for vulnerability research and binary reverse engineering, with early access through Daybreak Red.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-cyber/">Introducing GPT ‑ 6 . 2 Cyber and cyber-critical models in... | OpenAI</a></li>

</ul>
</details>

**Tags**: `#人工智能`, `#网络安全`, `#漏洞利用`, `#基准测试`

---

<a id="item-tech-news-10"></a>
### [Moonshot AI announces Kimi K3.2 Flash](https://mp.weixin.qq.com/s/y3ARlOFyQjcdhjWur7eg4g) ⭐️ 7.0/10

Moonshot AI says Kimi K3.2 Flash is rolling out across Kimi products from December 22, with full user coverage expected within 24 hours. The company claims the model supports a 1 million-token context window and image and video input, but says it remains less capable than K3.1 Pro on difficult problems; no benchmarks were provided. API access and model weights are planned for the coming weeks, with API pricing of 2 yuan per million input tokens, 8 yuan per million output tokens and 0.04 yuan per million cache-hit tokens.

telegram · zaihuapd · Dec 22, 02:09

**「Background」** A context window is the amount of information a model can work with in a single request, measured in tokens.

**Tags**: `#large language models`, `#multimodal AI`, `#model pricing`, `#Moonshot AI`

---
{% endraw %}
