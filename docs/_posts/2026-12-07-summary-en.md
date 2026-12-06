---
layout: default
title: "Horizon Summary: 2026-12-07 (EN)"
date: 2026-12-07
lang: en
---

> From 32 items, 10 important content pieces were selected

---

**Technology News**
1. [OpenSSH adds composite ML-DSA-87 and ECDSA P-384 signatures](#item-tech-news-1) ⭐️ 8.0/10
2. [Tencent’s Hy4 and HyProver: reported math benchmark results](#item-tech-news-2) ⭐️ 7.0/10
3. [Anthropic and OpenAI Accelerate Post-Quantum Migration](#item-tech-news-3) ⭐️ 7.0/10
4. [Tianwen-2 Collects First Sample from Asteroid 2016 HO3](#item-tech-news-4) ⭐️ 7.0/10
5. [China’s Cybersecurity Bureau Reports AI Training Data Compliance Problems](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI’s $3 Billion Ad Run Rate Reportedly Based on One Day](#item-tech-news-6) ⭐️ 6.0/10
7. [The Bitter Lesson for Agent Memory](#item-tech-news-7) ⭐️ 6.0/10
8. [Gaia Unveils Map of Two Billion Stars](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenBridge Design System for Industrial Interfaces](#item-tech-news-9) ⭐️ 6.0/10
10. [Local models are good enough for some tasks, blog argues](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenSSH adds composite ML-DSA-87 and ECDSA P-384 signatures](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) ⭐️ 8.0/10

An OpenSSH portable commit adds support for composite signatures using ML-DSA-87 and ECDSA P-384. The supplied information does not establish when the change will appear in a release or be deployed.

hackernews · weeha · Dec 6, 05:37 · [Discussion](https://news.ycombinator.com/item?id=50781297)

**「How composite signatures work」** Composite signatures combine a post-quantum algorithm with a classical one. In this scheme, both the ML-DSA-87 and ECDSA P-384 signatures must verify.

**「Discussion」** One commenter welcomed the composite approach, while another expressed concern that simultaneous cryptographic changes across many projects could introduce implementation errors.

<details><summary>References</summary>
<ul>
<li><a href="https://dzen.ru/b/axUttPRvrBHtPz8y">OpenSSH добавил гибридную подпись ML - DSA - 87 и ECDSA P - 384 ...</a></li>

</ul>
</details>

**Tags**: `#OpenSSH`, `#post-quantum cryptography`, `#digital signatures`, `#security`

---

<a id="item-tech-news-2"></a>
### [Tencent’s Hy4 and HyProver: reported math benchmark results](https://hy.tencent.ai/research/hymath?langVersion=en) ⭐️ 7.0/10

A Tencent research item discusses open-source models as mathematical research assistants. A commenter reports that Tencent’s Hy4 and HyProver systems solved 65 of 140 open benchmark problems: 52 with Hy4 alone and 13 more with HyProver, a multi-agent theorem-proving system. The supplied material does not independently substantiate those results or explain the benchmark methodology.

hackernews · iamjs · Dec 6, 16:04 · [Discussion](https://news.ycombinator.com/item?id=50784883)

**「Background」** Lean is a proof assistant that checks mathematical proofs written in a formal language. Automated theorem-proving systems can use its feedback to revise candidate proofs.

**「Community discussion」** One commenter argued that Lean’s verification feedback, together with substantial computation, may deserve more credit than the models themselves. Another asked how difficult or notable the benchmark problems were.

**Tags**: `#AI for mathematics`, `#open-source models`, `#automated theorem proving`, `#Lean`

---

<a id="item-tech-news-3"></a>
### [Anthropic and OpenAI Accelerate Post-Quantum Migration](https://www.anthropic.com/news/joint-statement-cryptography) ⭐️ 7.0/10

Anthropic and OpenAI say their researchers independently found longstanding mathematical weaknesses in some cryptography used to protect the internet while testing unreleased models. The companies say the weaknesses do not affect NIST’s post-quantum standards and pose no imminent threat to the public. They report notifying the US government and bringing forward their own systems’ migration to post-quantum cryptography to the first half of 2027, with critical systems transitioning earlier. The report names no affected algorithms or technical evidence, and the claims have not been independently verified in the supplied material.

telegram · zaihuapd · Dec 6, 01:12

**「Background」** Post-quantum cryptography is designed to resist attacks by quantum computers. Horizon’s December 4 digest reported that Anthropic and OpenAI had joined six other tech companies in endorsing faster adoption of NIST’s post-quantum standards; they have now accelerated the migration of their own systems to 2027.

<details><summary>References</summary>
<ul>
<li><a href="https://www.anthropic.com/news/joint-statement-cryptography">Joint statement from Anthropic and OpenAI on recent advances in...</a></li>
<li><a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">2026-12-04 — Eight Tech Companies Endorse Faster Post-Quantum Migration</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#post-quantum-security`, `#AI-research`, `#internet-security`

---

<a id="item-tech-news-4"></a>
### [Tianwen-2 Collects First Sample from Asteroid 2016 HO3](https://www.globaltimes.cn/page/202612/1375665.shtml) ⭐️ 7.0/10

China’s space agency says Tianwen-2 successfully collected its first sample from asteroid 2016 HO3 on Saturday. The spacecraft autonomously aligned with the sampling area from 30 meters above the surface, descended vertically, touched down at 11:59, and lifted off after sampling. It plans further sampling and scientific exploration before departing for Earth in April 2027.

telegram · zaihuapd · Dec 6, 07:39

**「Background」** Since rendezvousing with asteroid 2016 HO3 on July 1, 2026, Tianwen-2 has collected high-resolution images, spectra and thermal radiation data.

**Tags**: `#space exploration`, `#robotics`, `#autonomous systems`, `#asteroid sampling`

---

<a id="item-tech-news-5"></a>
### [China’s Cybersecurity Bureau Reports AI Training Data Compliance Problems](https://mp.weixin.qq.com/s/fdZUBgsiKn0VWarOst-XnA) ⭐️ 7.0/10

China’s Ministry of Public Security cybersecurity bureau said inspections of registered AI models and services in 2026 found problems with training data sourcing, labeling or use at more than 60% of inspected companies. It also said more than 200 AI services had not implemented the required cybersecurity protection classification system. The report did not provide the inspection sample size or methods.

telegram · zaihuapd · Dec 6, 08:43

**「Background」** A public-facing AI application can use a model developed by another provider. The underlying model and the application that delivers it to users are distinct layers of the service.

**「Application requirements」** According to the bureau, registration of an underlying model does not exempt applications using it from compliance requirements: applications offering services to the public must complete their own registration and security assessment.

**Tags**: `#人工智能监管`, `#大模型`, `#训练数据`, `#网络安全合规`

---

<a id="item-tech-news-6"></a>
### [OpenAI’s $3 Billion Ad Run Rate Reportedly Based on One Day](https://twitter.com/ns123abc/status/2128911006709457268) ⭐️ 6.0/10

A social media post claims OpenAI’s CFO said the company’s $3 billion annualized advertising revenue figure was calculated from a single day’s revenue. The supplied material does not independently verify the full context; annualizing one day does not establish that revenue will continue at that rate.

hackernews · Noaidi · Dec 6, 14:46 · [Discussion](https://news.ycombinator.com/item?id=50784182)

**「Background」** ChatGPT’s advertising business launched in February, according to Adweek. An annualized revenue run rate projects a full year from a shorter period of sales; it is not revenue already earned and may not reflect a sustainable pace.

**「Discussion」** One commenter who said they watched the full clip argued that the CFO disclosed the one-day basis and cautioned that revenue would not be consistent in the short term. Another questioned the usefulness of extrapolating from such a short period.

<details><summary>References</summary>
<ul>
<li><a href="https://www.adweek.com/media/chatgpt-ads-hit-a-3b-run-rate-as-openais-growth-stalls/">ChatGPT Ads Hit a $3B Run Rate as OpenAI&#x27;s Growth Stalls - Adweek</a></li>

</ul>
</details>

**Tags**: `#OpenAI`, `#AI industry`, `#advertising`, `#revenue metrics`

---

<a id="item-tech-news-7"></a>
### [The Bitter Lesson for Agent Memory](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) ⭐️ 6.0/10

The essay examines whether AI agents benefit from processing memories or retaining raw logs. One commenter describes its claim as being that event processing offers no advantage over raw logs for advanced models, but the article’s methods and results were not supplied, so the evidence and scope cannot be assessed.

hackernews · tosh · Dec 6, 00:06 · [Discussion](https://news.ycombinator.com/item?id=50779419)

**「Background」** Agent memory stores information from past interactions for use in future tasks. One approach retains searchable event logs; another processes those records into higher-level representations, such as wiki-style entries, which can omit details from the originals.

**「Community discussion」** A commenter cautioned against treating the reported finding as universally applicable, while another argued for preserving information until it must be discarded. The essay’s author framed useful memory as information that reduces future uncertainty, including information about users and their preferences.

<details><summary>References</summary>
<ul>
<li><a href="https://listedarticles.com/articles/the-bitter-lesson-for-agent-memory">The bitter lesson for agent memory - Listed Articles</a></li>

</ul>
</details>

**Tags**: `#AI agents`, `#agent memory`, `#large language models`, `#information preservation`

---

<a id="item-tech-news-8"></a>
### [Gaia Unveils Map of Two Billion Stars](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) ⭐️ 6.0/10

ESA has announced a Gaia map covering two billion stars in our galaxy and beyond. The available description does not specify the data included or how to access them.

hackernews · rexbee · Dec 6, 02:14 · [Discussion](https://news.ycombinator.com/item?id=50780204)

**「Background」** Gaia is an ESA mission designed to map the Milky Way. The new dataset draws on 66 months of observations, roughly half of the mission’s 11-year lifetime.

**「Impact」** Researchers and developers can access Gaia DR4 or subsets through the Gaia ESA Archive and partner data centres, rather than storing the entire 400 TB release locally.

**「Community discussion」** One developer said they planned to use Gaia data in a new Teskooano star map, initially covering 150 parsecs around Earth, but had found a bug while merging ESA binary-star data. Another commenter raised concerns about fitting the dataset into personal-computer memory and efficiently loading it for visualization.

<details><summary>References</summary>
<ul>
<li><a href="https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond">Gaia unveils two - billion - star map of our galaxy and beyond</a></li>
<li><a href="https://www.esa.int/directorates/about-us/directorates/science">Charting the cosmos, understanding our origins. Discover the ESA...</a></li>
<li><a href="https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond">Gaia unveils two-billion-star map of our galaxy and beyond</a></li>
<li><a href="https://www.cosmos.esa.int/web/gaia/dr4">COSMOS Gaia DR4 content - Gaia - Cosmos - cosmos.esa.int</a></li>

</ul>
</details>

**Tags**: `#astronomy`, `#scientific-data`, `#star-mapping`

---

<a id="item-tech-news-9"></a>
### [OpenBridge Design System for Industrial Interfaces](https://www.openbridge.no/) ⭐️ 6.0/10

OpenBridge is a design system for industrial interfaces, including maritime applications. Commenters report that it is built with Lit and cite the project’s stated alignment with IEC 62288, IMO guidelines, and DNV class notations.

hackernews · starkparker · Dec 5, 21:31 · [Discussion](https://news.ycombinator.com/item?id=50778049)

**「Background」** A design system provides shared guidance for building consistent interfaces across complex industrial systems. One commenter noted that ship bridges are often kept very dark to preserve visibility outside, which affects display design.

**「Community discussion」** One commenter argued that low-contrast colors can be appropriate on ship bridges, where darkness helps crews see outside. Another criticized the project’s mobile experience, reporting overlapping menus and background scrolling beneath a dropdown.

<details><summary>References</summary>
<ul>
<li><a href="https://www.openbridge.no/about-openbridge">About OpenBridge | Explore maritime UI standards — OpenBridge</a></li>

</ul>
</details>

**Tags**: `#industrial UI`, `#design systems`, `#maritime`, `#Lit`, `#usability`

---

<a id="item-tech-news-10"></a>
### [Local models are good enough for some tasks, blog argues](https://www.potluria.com/blog/local-models-are-good-enough-now) ⭐️ 6.0/10

A blog post argues that locally run models are now good enough for some tasks. The available excerpts do not establish how broadly that conclusion applies or provide a systematic performance comparison.

hackernews · potluri · Dec 6, 12:32 · [Discussion](https://news.ycombinator.com/item?id=50783316)

**「Background」** Local inference runs a model on the user’s own hardware rather than sending requests to a cloud service. Quantization reduces the precision of model weights to lower memory requirements, but can trade off output quality.

**「Community discussion」** Commenters disagreed about quality: one cautioned that an enthusiastic account of Qwen3.8-27B was atypical, while another recommended evaluating models against the user’s own tasks and requirements. A separate commenter reported running a 3-bit quantized Qwen 3.8 Flash Next at 77 tokens per second on a gaming PC, though the hardware details were not supplied.

**Tags**: `#local LLMs`, `#open-weight models`, `#inference`, `#model evaluation`

---