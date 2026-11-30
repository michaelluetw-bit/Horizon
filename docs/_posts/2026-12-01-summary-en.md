---
layout: default
title: "Horizon Summary: 2026-12-01 (EN)"
date: 2026-12-01
lang: en
---

> From 32 items, 10 important content pieces were selected

---

**Technology News**
1. [CDN77 Investigates Linux TCP Throttling Under Cgroup Memory Pressure](#item-tech-news-1) ⭐️ 8.0/10
2. [ASML and TSMC Plan Larger EUV Masks](#item-tech-news-2) ⭐️ 8.0/10
3. [Nvdriver proposes a Rust Linux kernel driver for Nvidia GPUs](#item-tech-news-3) ⭐️ 7.0/10
4. [Amazon Plans to Sell Its AI Chips to Other Companies](#item-tech-news-4) ⭐️ 7.0/10
5. [ThreatBook Removes Open-Source CyberStrikeAI](#item-tech-news-5) ⭐️ 7.0/10
6. [China introduces export controls on certain legged robots](#item-tech-news-6) ⭐️ 7.0/10
7. [Apple Signs News Deals for Siri AI Answers](#item-tech-news-7) ⭐️ 7.0/10
8. [Roc Reaches Version 0.1.0 After Eight Years](#item-tech-news-8) ⭐️ 6.0/10
9. [Anthropic Limits Frontier Model Use and Delays Next Pretraining](#item-tech-news-9) ⭐️ 6.0/10
10. [Claude-assisted search yields dwarf planet candidate](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [CDN77 Investigates Linux TCP Throttling Under Cgroup Memory Pressure](https://www.cdn77.com/blog/debugging-nginx-linux-contribution) ⭐️ 8.0/10

A CDN77 debugging article examines TCP throttling associated with Linux cgroup memory pressure, according to the supplied discussion; the article itself was not provided. A commenter quoting the article says the kernel throttles sockets in a cgroup for one second when memory reclaim frees less than roughly 40% of the pages it scans, after scanning about 2 MB.

hackernews · josefinaspidlen · Nov 30, 13:15 · [Discussion](https://news.ycombinator.com/item?id=50699391)

**「Background」** Linux control groups \(cgroups\) organize processes for resource accounting and limits. When memory reclaim falls short in a cgroup, the kernel can shrink socket buffers across the group until the pressure clears.

**「Community discussion」** One commenter questioned why the reported pressure calculation does not account for the machine’s free memory. Another suggested the boot parameter \`cgroup.memory=nosocket\` as a possible workaround, with the tradeoff that socket memory would no longer count toward the cgroup’s limit.

<details><summary>References</summary>
<ul>
<li><a href="https://www.cdn77.com/blog/debugging-nginx-linux-contribution">Uncovering Hidden TCP Throttling in the Linux Kernel | CDN77.com</a></li>

</ul>
</details>

**Tags**: `#Linux kernel`, `#TCP`, `#cgroups`, `#network debugging`, `#memory management`

---

<a id="item-tech-news-2"></a>
### [ASML and TSMC Plan Larger EUV Masks](https://cn.nikkei.com/industry/itelectric-appliance/64910-2026-11-30-11-13-41.html) ⭐️ 8.0/10

ASML and TSMC reportedly plan to expand EUV lithography masks from 6-by-6 inches to 6-by-12 inches for chip processes beyond 2 nm. The companies aim to establish a pilot line for the larger masks by 2031 and bring new exposure equipment into practical use by 2033. The proposed size change would be the first update to the mask specification in more than 30 years. A projected doubling of exposure productivity is a simple estimate based on mask size, not a demonstrated result.

telegram · zaihuapd · Nov 30, 06:42

**「Background」** EUV lithography uses a patterned photomask to transfer circuit designs onto silicon wafers. According to the report, the current six-inch-square mask format has remained unchanged for more than 30 years.

**Tags**: `#EUV lithography`, `#semiconductor manufacturing`, `#photomasks`, `#ASML and TSMC`

---

<a id="item-tech-news-3"></a>
### [Nvdriver proposes a Rust Linux kernel driver for Nvidia GPUs](https://github.com/QuixiAI/nvdriver) ⭐️ 7.0/10

Nvdriver is presented as a clean-room, open-source Linux kernel driver written in Rust for Nvidia GPUs. The supplied material does not establish its supported GPUs, capabilities, or maturity.

hackernews · rreyes1979 · Nov 30, 12:24 · [Discussion](https://news.ycombinator.com/item?id=50698903)

**「Background」** NVIDIA already publishes its own Linux GPU kernel modules as open source, starting with the R515 driver release. Clean-room development aims to produce an independent implementation without copying proprietary source code.

**「Discussion」** A commenter with GPU driver experience questioned how a clean-room implementation could handle undocumented hardware settings that can cause difficult-to-reproduce crashes. Another asked how nvdriver differs from Nvidia’s existing open GPU kernel modules.

<details><summary>References</summary>
<ul>
<li><a href="https://developer.nvidia.com/blog/nvidia-releases-open-source-gpu-kernel-modules/">NVIDIA Releases Open -Source GPU Kernel Modules</a></li>

</ul>
</details>

**Tags**: `#Linux kernel`, `#GPU drivers`, `#Rust`, `#Nvidia`, `#open source`

---

<a id="item-tech-news-4"></a>
### [Amazon Plans to Sell Its AI Chips to Other Companies](https://www.ithome.com/1/034/264.htm) ⭐️ 7.0/10

Amazon plans to sell its in-house AI chips to other companies, rather than primarily renting access to them, CEO Andy Jassy said on an earnings call, according to Bloomberg. Jassy suggested direct sales could support a business worth $50 billion annually; executives said the chip business was growing more than 100% year over year and could reach $100 billion by the end of 2027. Those figures are projections, and founder Jeff Bezos believes the business could become Amazon’s fourth major pillar alongside Prime, its online marketplace and AWS.

telegram · zaihuapd · Nov 30, 05:55

**「Background」** Amazon has primarily rented access to its in-house AI chips rather than selling the hardware directly.

**Tags**: `#Amazon`, `#AI chips`, `#Semiconductors`, `#Technology industry`

---

<a id="item-tech-news-5"></a>
### [ThreatBook Removes Open-Source CyberStrikeAI](https://thehackernews.com/2026/11/threatbook-kills-open-source-version-of.html) ⭐️ 7.0/10

ThreatBook says it has permanently removed CyberStrikeAI, an open-source AI penetration-testing platform, from GitHub and other open-source communities because threat actors were misusing it to automate attacks. The company acquired the platform in late September and warned users that independently maintained forks remain accessible but may not be safe or reliable. Infrawatch reported that CyberStrikeAI accounted for 19.7% of the AI attack framework detections it tracked, second to ARTEX at 51.4%.

telegram · zaihuapd · Nov 30, 13:44

**「Background」** Penetration testing tools help identify security weaknesses by simulating attacks, but can also be used maliciously. ThreatBook acquired CyberStrikeAI in late September 2026.

**Tags**: `#AI安全`, `#渗透测试`, `#开源软件`, `#网络威胁`

---

<a id="item-tech-news-6"></a>
### [China introduces export controls on certain legged robots](https://www.news.cn/fortune/20261130/b5e6ada4ad54476bb917581e872cefb8/c.html) ⭐️ 7.0/10

China’s Ministry of Commerce announced export controls on certain advanced legged robots, related components and software, citing national security. The controls cover products with military uses, such as reconnaissance and explosive ordnance disposal, as well as dual-use products. Exporters must apply for a license before selling covered items overseas; the report does not specify technical thresholds or an effective date.

telegram · zaihuapd · Nov 30, 15:45

**「Background」** Legged robots use articulated limbs to move, which can help them navigate uneven terrain. Dual-use technologies have both civilian and military applications.

**Tags**: `#robotics`, `#export-controls`, `#dual-use-technology`, `#china`

---

<a id="item-tech-news-7"></a>
### [Apple Signs News Deals for Siri AI Answers](https://www.macrumors.com/2026/11/30/news-deals-to-improve-siri-ai/) ⭐️ 7.0/10

Apple announced commercial agreements with news organizations that will allow Siri AI to draw on their past reporting and breaking news when answering questions about current events, with links to the original articles. Partners include the Associated Press, BBC, CNN, The Guardian, the Australian Broadcasting Corporation, South Korea’s Chosun Ilbo and Canada’s Globe and Mail. Apple plans to add more outlets, including regional publishers, as Siri AI becomes available to more users; the report does not specify deal terms or rollout details.

telegram · zaihuapd · Nov 30, 16:15

**「Background」** News develops quickly, so answering current-events questions requires access to recent information; links to original reports let readers consult the underlying coverage.

**Tags**: `#苹果`, `#Siri`, `#人工智能`, `#新闻授权`

---

<a id="item-tech-news-8"></a>
### [Roc Reaches Version 0.1.0 After Eight Years](https://rtfeldman.com/roc-0.1.0) ⭐️ 6.0/10

The Roc programming language has reached version 0.1.0 after eight years of development. The supplied material does not describe the release’s specific features, compatibility, or availability.

hackernews · DrDeadCrash · Nov 30, 12:15 · [Discussion](https://news.ycombinator.com/item?id=50698834)

**「Background」** Roc is a functional programming language created by Richard Feldman. Its stated goals include compiling faster than Go and running nearly as fast as Rust; those are design aims, not independently verified results.

**「Developer experiences」** Developers using Roc praised its compilation speed, error handling, and development experience, with one reporting that they built the Joy web framework for client work. Another commenter said they were hesitant to try young languages without knowing whether they could support sophisticated applications such as web servers or GUIs.

<details><summary>References</summary>
<ul>
<li><a href="https://freewares.org/news/roc-0-1-0-is-out-the-fast-friendly-functional-language-gets-its-first-numbered-release-after-eight-years">Roc 0.1.0 released: functional language&#x27;s first numbered ...</a></li>

</ul>
</details>

**Tags**: `#Roc`, `#programming languages`, `#software development`, `#developer tools`

---

<a id="item-tech-news-9"></a>
### [Anthropic Limits Frontier Model Use and Delays Next Pretraining](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) ⭐️ 6.0/10

Anthropic CEO Dario Amodei says the company will not use a newly trained model that advances the AI frontier to research subsequent models for its first 14 days. He also says Anthropic has postponed its next model’s pretraining from November to January, by at least six weeks, to strengthen safety safeguards, with a further delay possible if progress is insufficient. Amodei says the delay was not prompted by a safety incident; Anthropic has also delayed full internal deployment of a frontier model and recently paused public releases of new frontier models.

hackernews · denysvitali · Nov 30, 13:35 · [Discussion](https://news.ycombinator.com/item?id=50699609)

**「Background」** Recursive self-improvement refers to using AI capabilities to develop more capable AI systems. Horizon’s September 13 digest reported that Amodei had argued for pacing frontier AI development; his latest post describes specific limits Anthropic says it will impose.

**「Community discussion」** Commenters questioned whether smaller or non-US labs would agree to slow down and whether competitive pressure would undermine a voluntary pause. Another argued for international cooperation, questioning whether competition’s resource costs produce better results.

<details><summary>References</summary>
<ul>
<li><a href="https://darioamodei.com/post/we-must-pace-the-frontier">2026-09-13 — We must pace the frontier</a></li>

</ul>
</details>

**Tags**: `#frontier-ai`, `#ai-governance`, `#ai-industry`, `#competition`

---

<a id="item-tech-news-10"></a>
### [Claude-assisted search yields dwarf planet candidate](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate) ⭐️ 6.0/10

An author reports finding a dwarf planet candidate with assistance from Claude. The supplied material does not establish that the candidate has been confirmed or provide details of its orbit.

hackernews · nhatcher · Nov 29, 23:39 · [Discussion](https://news.ycombinator.com/item?id=50693649)

**「Background」** The Vera C. Rubin Observatory repeatedly surveys the sky, and its public data can be searched for moving solar-system objects. Researchers can identify candidates by matching observations to possible orbits.

**「Community discussion」** One commenter emphasized the role of public Vera Rubin Observatory data in enabling searches by amateurs and professionals. Another noted that Claude spotted a bug in the orbit code but questioned whether that contribution deserved top billing over conventional scientific algorithms.

<details><summary>References</summary>
<ul>
<li><a href="https://www.scientificamerican.com/article/amateur-astronomers-and-ai-spot-a-potential-dwarf-planet/">Amateur astronomers and AI spot a potential dwarf planet</a></li>

</ul>
</details>

**Tags**: `#AI-assisted coding`, `#astronomy`, `#orbital mechanics`, `#scientific computing`

---