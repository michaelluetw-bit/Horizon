---
layout: default
title: "Horizon Summary: 2026-12-13 (EN)"
date: 2026-12-13
lang: en
---

> From 25 items, 10 important content pieces were selected

---

**Technology News**
1. [OpenAI introduces GPT-6.3 Astra](#item-tech-news-1) ⭐️ 8.0/10
2. [Researcher Reports MediaTek Wi-Fi Authentication Bypass](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenAI-hosted preprint addresses the abc conjecture](#item-tech-news-3) ⭐️ 7.0/10
4. [Cosmopolitan v5.0 Adds Embedded Binary Execution](#item-tech-news-4) ⭐️ 7.0/10
5. [Hotd0g iOS Sandbox Escape Disclosed](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI reportedly targets a possible IPO in early 2027](#item-tech-news-6) ⭐️ 7.0/10
7. [Huawei Forecasts 1 Trillion Yuan Revenue as Ascend Shipments Pass 1 Million](#item-tech-news-7) ⭐️ 7.0/10
8. [SECOM Certificate Serial Number Flaw Affects 1.01 Million Certificates](#item-tech-news-8) ⭐️ 7.0/10
9. [Detecting Unreported Random-Number Generation in Scientific Papers](#item-tech-news-9) ⭐️ 6.0/10
10. [TRACE Act Notes Prompt Debate Over Open-Model Access](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenAI introduces GPT-6.3 Astra](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) ⭐️ 8.0/10

OpenAI has introduced GPT-6.3 Astra, with three times the usage allowance of GPT-6.2 Astra for ChatGPT Plus, Pro and Business users and a claimed 25% speed increase in standard and fast API modes. OpenAI reports that Astra outperforms Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.1 at one-tenth of Fable’s cost per task. Separately, Artificial Analysis rates Fable 5.2 Max one point ahead of Astra Max, but says Fable uses about 230,000 more output tokens per task.

rss · Simon Willison · Dec 11, 22:30

**「Background」** Horizon’s November 18 digest reported that OpenAI had introduced GPT-6.2 Astra for demanding projects. OpenAI says its successor offers three times the usage allowance for ChatGPT Plus, Pro and Business users.

**「For developers」** The Responses API accepts audio directly and supports video understanding through a tool; developers can upload video to OpenAI or implement client-side handling of video\_read\_call. An experimental persistent reasoning option lets developers give the model up to 24 hours to work toward a conclusion across tool calls.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/">2026-11-18 — OpenAI introduces GPT-6.2 Astra and Sol</a></li>

</ul>
</details>

**Tags**: `#GPT-6.3 Astra`, `#OpenAI`, `#AI benchmarks`, `#model costs`

---

<a id="item-tech-news-2"></a>
### [Researcher Reports MediaTek Wi-Fi Authentication Bypass](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

Security researcher Mohammed al-Ramadany says a flaw in MediaTek’s mt\_wifi driver allowed passwordless access to WPA2 and WPA3 networks in tests on a GL.iNet GL-MT6000 router. He also claims attackers could recover WPA3 session keys or trigger a router reboot before authentication. He says none of the firmware he examined fixed the flaws, but the wider range of affected devices is unclear.

telegram · zaihuapd · Dec 12, 15:44

**「Background」** WPA2 and WPA3 are Wi-Fi security standards that authenticate devices before allowing access to a protected network. A flaw in a router’s implementation can undermine that authentication without necessarily being a flaw in the standards themselves.

**Tags**: `#网络安全`, `#Wi-Fi`, `#联发科`, `#认证绕过`

---

<a id="item-tech-news-3"></a>
### [OpenAI-hosted preprint addresses the abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 7.0/10

An OpenAI-hosted preprint titled “The abc conjecture” has been posted on GitHub. The paper’s contents are not available in the supplied source, so its claims and any independent validation cannot be established here.

hackernews · asdfologist · Dec 12, 18:11 · [Discussion](https://news.ycombinator.com/item?id=50867875)

**「Background」** The abc conjecture concerns coprime positive integers a, b and c satisfying a + b = c. It states that, for every ε &gt; 0, the ratio c/rad\(abc\)^\(1+ε\) has an upper bound, where rad\(abc\) is the product of the distinct primes dividing abc.

**「Community discussion」** One commenter reported that an associated Lean proof comprises roughly 100,000 lines, excluding mathlib; that description has not been independently verified here. Another highlighted a quoted description of a connection between number theory and the Euclidean geometry of tensors.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md">math/preprints/The-abc-conjecture-December-11-2026 ... - GitHub</a></li>

</ul>
</details>

**Tags**: `#abc-conjecture`, `#formal-verification`, `#lean`, `#number-theory`

---

<a id="item-tech-news-4"></a>
### [Cosmopolitan v5.0 Adds Embedded Binary Execution](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) ⭐️ 7.0/10

Cosmopolitan Libc v5.0 has been released. A contributor says it can execute binaries stored in a program’s built-in ZIP filesystem, allowing a program and its utilities to ship as a single binary. On Linux, the feature uses memfd to avoid extracting those files to disk.

hackernews · rowbin · Dec 11, 23:10 · [Discussion](https://news.ycombinator.com/item?id=50860580)

**「Background」** Cosmopolitan Libc provides a C toolchain for building portable executables that run natively across multiple operating systems without an interpreter or virtual machine. Its executable format can also contain a ZIP-based filesystem.

**「Community discussion」** One commenter said ClickHouse uses a patched Musl for fully static builds, with changes including replacement string functions and an allocator, DNS resolver fixes, and assembly adjustments. They said the project had also considered Cosmopolitan Libc.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/jart/cosmopolitan/releases">Releases · jart/cosmopolitan · GitHub</a></li>

</ul>
</details>

**Tags**: `#Cosmopolitan Libc`, `#portable binaries`, `#static linking`, `#systems programming`

---

<a id="item-tech-news-5"></a>
### [Hotd0g iOS Sandbox Escape Disclosed](https://github.com/lostfnm/hotd0g) ⭐️ 7.0/10

Security researcher lostfnm disclosed Hotd0g, a purported iOS sandbox escape that could let an app read and write some data belonging to other apps. The researcher says it affects iOS 15.0 through 27.3 RC and remained unpatched when disclosed on December 11, after being reported to Apple on July 24, 2026. The affected versions and repair status have not been independently verified in the supplied source.

telegram · zaihuapd · Dec 12, 01:13

**「Background」** iOS sandboxes normally isolate apps and restrict their access to other apps’ data. A sandbox escape bypasses some of those restrictions, but does not necessarily grant unrestricted access to the device.

**「Impact」** If the researcher’s claim holds, a malicious app could compromise the privacy or integrity of some data stored by other apps. Users should be cautious about installing unfamiliar apps; the researcher says no fix was available at disclosure.

**Tags**: `#iOS`, `#沙箱逃逸`, `#安全漏洞`, `#移动安全`

---

<a id="item-tech-news-6"></a>
### [OpenAI reportedly targets a possible IPO in early 2027](https://www.businessinsider.com/openai-to-aim-for-a-first-half-of-2027-2026-12) ⭐️ 7.0/10

OpenAI is telling IPO professionals it is working toward a listing in the first half of 2027, Business Insider reports. A person who recently discussed timing with management said the company privately aims to be ready as early in the year as possible. CFO Sarah Friar and President Greg Brockman have previously said a 2027 listing was likely, and the report says an IPO valuation would need to exceed the $1.25 trillion valuation of OpenAI’s recent funding round.

telegram · zaihuapd · Dec 12, 02:49

**「Background」** OpenAI CFO Sarah Friar and President Greg Brockman had previously said a listing sometime in 2027 was likely. Horizon’s December 6 digest reported that Brockman had told staff to prioritize near-term revenue ahead of a purported 2027 IPO.

<details><summary>References</summary>
<ul>
<li><a href="https://news.bloomberglaw.com/antitrust/openai-tells-staff-to-target-revenue-as-north-star-before-ipo">2026-12-06 — OpenAI Reportedly Shifts Focus From Users to Revenue</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#IPO`, `#AI industry`, `#finance`

---

<a id="item-tech-news-7"></a>
### [Huawei Forecasts 1 Trillion Yuan Revenue as Ascend Shipments Pass 1 Million](https://finance.sina.com.cn/jjxw/2026-12-12/doc-inkcvtym2991128.shtml) ⭐️ 7.0/10

Huawei rotating chairman Xu Zhijun said the company’s 2026 revenue could exceed 1 trillion yuan for the first time, according to a report citing Huawei’s internal community. He said Ascend shipments in 2026 had passed 1 million, exceeding expectations, though the report did not specify the shipment unit. Xu also projected tenfold Ascend growth over five years and roughly annual chip generations, each doubling computing power; these are forecasts, not measured results.

telegram · zaihuapd · Dec 12, 06:17

**「Background」** Huawei reported revenue of 880.9 billion yuan for 2025.

<details><summary>References</summary>
<ul>
<li><a href="https://www.huawei.com/en/news/2026/3/annual-report-2025">Huawei Releases 2025 Annual Report: Performance in Line with ...</a></li>

</ul>
</details>

**Tags**: `#Huawei`, `#Ascend`, `#AI hardware`, `#semiconductor industry`

---

<a id="item-tech-news-8"></a>
### [SECOM Certificate Serial Number Flaw Affects 1.01 Million Certificates](https://bugzilla.mozilla.org/show_bug.cgi?id=2096366) ⭐️ 7.0/10

Approximately 1.01 million certificates issued by Japan’s SECOM Trust Systems were affected by insufficiently random, reproducible serial numbers, according to a Mozilla Bugzilla report. Some of SECOM’s issuing environments seeded their random-number generators with startup time. SECOM replaced the generator on November 5, 2026, and subsequently issued certificates are unaffected; as of November 30, 143,179 affected certificates remained valid. The report provides no evidence of attacks exploiting the flaw.

telegram · zaihuapd · Dec 12, 13:39

**「Background」** Certificate authorities issue digital certificates that bind public keys to identities, such as website domains. Publicly trusted certificate requirements call for serial numbers generated using a cryptographically secure pseudorandom number generator.

<details><summary>References</summary>
<ul>
<li>2096366 - SECOM: Predictable subscriber certificate serial numbers due to time-dependent seeding of SHA1PRNG</li>

</ul>
</details>

**Tags**: `#证书颁发机构`, `#PKI`, `#随机数生成`, `#网络安全`

---

<a id="item-tech-news-9"></a>
### [Detecting Unreported Random-Number Generation in Scientific Papers](https://moreisdifferent.blog/p/detecting-random-number-generator) ⭐️ 6.0/10

An article examines detecting unreported random-number generation in scientific papers, raising questions about whether published data represent real observations. The available material does not describe the detection method or establish its reliability.

hackernews · RachelF · Dec 11, 21:40 · [Discussion](https://news.ycombinator.com/item?id=50859662)

**「Background」** Researchers can legitimately use random-number generators to create synthetic data for testing methods. Disclosed synthetic data are distinct from fabricated data presented as real observations.

**「Discussion」** One commenter cautioned that random numbers can legitimately generate synthetic data for testing methods, and questioned whether the figures discussed represented synthetic data or real observations. Another argued that journals and conferences should require the code and data used to create figures to be made public.

**Tags**: `#research-integrity`, `#scientific-computing`, `#random-number-generation`, `#reproducibility`

---

<a id="item-tech-news-10"></a>
### [TRACE Act Notes Prompt Debate Over Open-Model Access](https://neilmacintyre.com/posts/trace-act/) ⭐️ 6.0/10

A post titled “Notes on the TRACE Act” prompted discussion about the proposal’s potential effects on open AI model hosting and access. The article text and bill provisions were not supplied, so the proposal’s scope and effects cannot be verified.

hackernews · neil\_macintyre · Dec 12, 05:16 · [Discussion](https://news.ycombinator.com/item?id=50862859)

**「Background」** Open-weight models make their trained parameters available for others to download and run. Horizon’s December 11 digest reported that the proposed TRACE Act would require identity checks for uploads and downloads of certain AI models and tools on hosting platforms, including some associated with countries of concern.

**「Impact」** If enacted as described, the proposal would require hosting platforms to verify the identities of users uploading or downloading covered AI models, adding an identity-registration step for access.

**「Community discussion」** One commenter argued that hosts might block downloads to avoid record-retention and reporting obligations, even if the bill does not authorize blocking downloads for compliant users. Another argued that access to open models is important for free speech and independent thought.

<details><summary>References</summary>
<ul>
<li><a href="https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools">2026-12-11 — TRACE Act Proposes Identity Checks for Some AI Model Transfers</a></li>
<li><a href="https://www.semafor.com/article/12/09/2026/bipartisan-duo-wants-to-trace-ai-model-use">Bipartisan duo wants to trace AI model use | Semafor</a></li>

</ul>
</details>

**Tags**: `#AI regulation`, `#open-source AI`, `#model hosting`, `#technology policy`

---