---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

> From 35 items, 10 important content pieces were selected

---

**Technology News**
1. [GPT-6.3 Astra: Reported Audio Processing and Persistent Mode](#item-tech-news-1) ⭐️ 8.0/10
2. [HCP Terraform remains suspended after unauthorized access](#item-tech-news-2) ⭐️ 8.0/10
3. [Critical orjson vulnerabilities remain unpatched](#item-tech-news-3) ⭐️ 8.0/10
4. [Nvidia Plans to Retain Ownership of Some Overseas AI Chips](#item-tech-news-4) ⭐️ 7.0/10
5. [OpenAI-Affiliated Company Registers Shanghai Subsidiary](#item-tech-news-5) ⭐️ 7.0/10
6. [Home Assistant 2026.12.2 fixes security flaw and limits cloud access](#item-tech-news-6) ⭐️ 7.0/10
7. [Post Alleges Amodei Seeks Open-Model Restrictions Through TRACE Act](#item-tech-news-7) ⭐️ 6.0/10
8. [UK Police Reportedly Use Phone-Extraction Technology Against Activists](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenFace proposes a permanent archive for open-source AI models](#item-tech-news-9) ⭐️ 6.0/10
10. [Reported compromise of passport, visa and immigration systems](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [GPT-6.3 Astra: Reported Audio Processing and Persistent Mode](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 8.0/10

Discussion excerpts describe GPT-6.3 Astra as processing audio directly and offering a new “persistent” effort mode that can run for up to 24 hours. One commenter says the mode is expensive and not always better. Another quotes claims that ChatGPT Plus, Pro, and Business users will get three times the usage of GPT-6.2 Astra and that standard and fast API serving speeds are increasing by 25%. The announcement itself was not supplied, so these capabilities and claims could not be verified from it.

hackernews · sfkgtbor · Dec 11, 18:57 · [Discussion](https://news.ycombinator.com/item?id=50857431)

**「Background」** Horizon’s November 18 digest reported that OpenAI introduced GPT-6.2 Astra for demanding projects, with API access under the model name gpt-6.2-astra. GPT-6.3 Astra is its successor.

**「Community discussion」** One commenter sees direct audio processing as the most significant feature because it could capture tone and background sounds that transcripts miss. Another says persistent mode addresses a common complaint that GPT-6.2 Astra stopped before finishing work.

<details><summary>References</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/">2026-11-18 — OpenAI introduces GPT-6.2 Astra and Sol</a></li>

</ul>
</details>

**Tags**: `#large language models`, `#multimodal AI`, `#AI agents`, `#model inference`

---

<a id="item-tech-news-2"></a>
### [HCP Terraform remains suspended after unauthorized access](https://twitter.com/GergelyOrosz/status/2131369752366821563) ⭐️ 8.0/10

A community commenter quoted a HashiCorp bulletin update saying unauthorized access to the HCP Terraform environment affected a small subset of customers, who were notified directly. The quoted update says HCP Terraform services remain suspended while security hardening continues ahead of restoration. The available material does not establish what data was exposed or when service will resume.

hackernews · frostbyte64 · Dec 11, 13:44 · [Discussion](https://news.ycombinator.com/item?id=50852885)

**「Background」** Horizon’s December 10 digest reported unauthorized access to HCP Terraform but did not establish the scope or whether customer secrets were exposed. HashiCorp suspended the cloud-hosted Terraform service to contain the incident; its latest update says a small subset of customers were affected, but the scope of exposure remains unclear.

**「Community discussion」** Several commenters criticized HashiCorp’s communication, with one saying their company had received no direct alert and another reporting an audit of Terraform calls and difficulty accessing state-file backups. These are individual user reports, not independently verified findings.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bleepingcomputer.com/news/security/hashicorp-confirms-terraform-cloud-breach-suspends-services/">HashiCorp confirms Terraform cloud breach, suspends services</a></li>
<li><a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844">2026-12-10 — HashiCorp Reports Unauthorized Access to HCP Terraform</a></li>

</ul>
</details>

**Tags**: `#HashiCorp`, `#Terraform`, `#security breach`, `#cloud infrastructure`

---

<a id="item-tech-news-3"></a>
### [Critical orjson vulnerabilities remain unpatched](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/) ⭐️ 8.0/10

Trail of Bits reports finding critical vulnerabilities in orjson, a Python/C JSON parsing library, but says it was unable to get the maintainer to release a patched version. The source does not describe the vulnerability mechanics or identify affected versions.

rss · Simon Willison · Dec 11, 08:30

**「Background」** JSON is a common format for exchanging structured data, and parsers convert it into objects that programs can use. A Python application can depend on orjson indirectly when another package uses it.

**「What users should do」** Applications that parse untrusted JSON should consider removing orjson or switching to Trail of Bits’ meteorjson fork. Users should also check for indirect dependencies: the source lists vLLM, AutoGPT, Streamlit and DSPy among packages that depend on orjson.

**Tags**: `#orjson`, `#security vulnerabilities`, `#Python`, `#JSON parsing`, `#supply chain security`

---

<a id="item-tech-news-4"></a>
### [Nvidia Plans to Retain Ownership of Some Overseas AI Chips](https://www.reuters.com/business/us-lawmakers-grill-nvidia-ceo-classified-intelligence-briefing-2026-12-10/) ⭐️ 7.0/10

Nvidia CEO Jensen Huang told a closed-door U.S. House hearing that the company plans to retain ownership of AI chips supplied to some overseas cloud providers and inspect them periodically to prevent their diversion to China. The scope and implementation of the plan remain unclear.

telegram · zaihuapd · Dec 11, 01:56

**「Background」** Horizon’s November 25 digest reported that Singapore was investigating Megaspeed’s Nvidia chip purchases and that the US had placed the company on a trade blacklist, citing a significant risk of diversion to unauthorized users. Diversion had not been confirmed at the time.

**「Implications」** Affected overseas cloud providers would use chips owned by Nvidia and be subject to periodic inspections. Jim Himes, the top Democrat on the House Intelligence Committee, said the proposed measures came too late and did not go far enough; authorities in the U.S. and Singapore are investigating whether former Nvidia customer Megaspeed smuggled advanced chips to China.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bloomberg.com/news/articles/2026-11-24/singapore-won-t-be-conduit-to-skirt-us-chip-curbs-wong-says">2026-11-25 — 新加坡調查 Megaspeed 晶片交易，拒當管制規避通道</a></li>

</ul>
</details>

**Tags**: `#Nvidia`, `#AI chips`, `#export controls`, `#cloud infrastructure`

---

<a id="item-tech-news-5"></a>
### [OpenAI-Affiliated Company Registers Shanghai Subsidiary](https://www.stcn.com/article/detail/4376828.html) ⭐️ 7.0/10

An OpenAI-affiliated company has established a wholly owned subsidiary in Shanghai, reportedly its first physical company in China. Registered on October 12, 2026, Aolian \(Shanghai\) Supply Chain Management Co., Ltd. has subscribed capital of 500,000 yuan and lists supply-chain management, software development and goods imports and exports among its permitted activities. Reports identify its owner, OAI International, Inc., as a company under OpenAI Group PBC; the registration does not establish the scale of the subsidiary’s operations or specific product plans.

telegram · zaihuapd · Dec 11, 07:15

**「Background」** A wholly owned subsidiary is a separate legal entity controlled by a single owner. Its registered business scope describes activities it may undertake, not necessarily those it is already conducting.

**Tags**: `#OpenAI`, `#China`, `#AI industry`, `#supply chain`

---

<a id="item-tech-news-6"></a>
### [Home Assistant 2026.12.2 fixes security flaw and limits cloud access](https://ourl.co/155675) ⭐️ 7.0/10

Home Assistant has released an emergency 2026.12.2 security update addressing a vulnerability in its orjson dependency by replacing the library with a temporary fork maintained by a security company. Users are advised to upgrade both Core and Supervisor to 2026.12.2. Home Assistant Link cloud remote access will be forcibly disabled for users running 2026.12.1 or earlier.

telegram · zaihuapd · Dec 11, 11:27

**「Background」** Home Assistant Link, formerly Home Assistant Cloud, provides cloud-based remote access to Home Assistant instances.

**「What users can do」** Affected users can temporarily re-enable remote access through their Nabu Casa account page, or access their instance locally to upgrade before turning remote access back on.

<details><summary>References</summary>
<ul>
<li><a href="https://community.home-assistant.io/t/critical-security-update-in-home-assistant-2026-12-2/1039184">Critical security update in Home Assistant 2026.12.2</a></li>

</ul>
</details>

**Tags**: `#Home Assistant`, `#安全更新`, `#orjson`, `#智能家居`

---

<a id="item-tech-news-7"></a>
### [Post Alleges Amodei Seeks Open-Model Restrictions Through TRACE Act](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) ⭐️ 6.0/10

A post alleges that Anthropic CEO Dario Amodei wants to use the TRACE Act to undermine open-weight AI models. The supplied material does not establish what the act proposes or substantiate the allegation about Amodei.

hackernews · theorchid · Dec 11, 12:28 · [Discussion](https://news.ycombinator.com/item?id=50852005)

**「Background」** Open-weight models make their trained parameters available, allowing others to run and adapt them. Horizon’s July 29 digest reported that Amodei said he did not oppose open-weight models, while expressing concern about Chinese AI development and supporting export controls and safety testing.

**「Community discussion」** One commenter reported that Senate staffers they briefed reacted negatively to the idea of restricting open models, but said they were unsure how much political support the idea had. Another asked where to find grassroots organizations opposing bills like the TRACE Act.

<details><summary>References</summary>
<ul>
<li><a href="https://techcrunch.com/2026/07/27/anthropics-dario-amodei-responds-doesnt-oppose-open-weight-models-but-fears-chinese-ai/">2026-07-29 — 🤖 Anthropic CEO Dario Amodei 澄清：不反对开放权重模型，但担忧中国 AI</a></li>

</ul>
</details>

**Tags**: `#AI policy`, `#open-weight models`, `#Anthropic`, `#AI regulation`

---

<a id="item-tech-news-8"></a>
### [UK Police Reportedly Use Phone-Extraction Technology Against Activists](https://zeteo.uk/p/revealed-how-uk-police-use-phone) ⭐️ 6.0/10

Zeteo reports that UK police are using phone-extraction technology against activists. The supplied material does not specify the tools, extraction methods, or legal circumstances involved.

hackernews · latein · Dec 11, 17:16 · [Discussion](https://news.ycombinator.com/item?id=50856029)

**「Background」** Phone-extraction software is used to retrieve data from devices for forensic examination. Separately, the UK’s Regulation of Investigatory Powers Act 2000 makes knowingly failing to comply with a section 49 disclosure notice an offence.

**「Discussion」** One commenter questioned the use of police resources against a person allegedly involved in Palestine activism. Another argued that existing UK powers to demand encryption keys or passwords create legal risks before phone-extraction technology is used.

<details><summary>References</summary>
<ul>
<li>Revealed: UK Police Are Using Phone-Extraction Technology Against Activists</li>
<li>Regulation of Investigatory Powers Act 2000, Section 53</li>

</ul>
</details>

**Tags**: `#digital-privacy`, `#mobile-security`, `#surveillance`, `#uk-policing`

---

<a id="item-tech-news-9"></a>
### [OpenFace proposes a permanent archive for open-source AI models](https://openface.co/) ⭐️ 6.0/10

OpenFace presents itself as a permanent archive for open-source AI models. The supplied material does not explain how the archive works or provide evidence supporting its permanence claim.

hackernews · RachelF · Dec 11, 08:57 · [Discussion](https://news.ycombinator.com/item?id=50850418)

**「Background」** Open-weight models make their learned parameters available for download and use, but may not include the training code or data needed to reproduce them.

**「Community discussion」** One commenter called for published file hashes to help users distinguish genuine models from derivatives and modified versions; verification would also require a trusted hash to compare against. Another argued that downloadable model weights are not necessarily open source if the training code and enough data detail to rebuild the model are unavailable.

**Tags**: `#AI models`, `#model archives`, `#open weights`, `#model integrity`

---

<a id="item-tech-news-10"></a>
### [Reported compromise of passport, visa and immigration systems](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) ⭐️ 6.0/10

An article describes a reported compromise involving passport, visa and immigration systems, but its contents were not supplied. The affected systems, method of compromise, extent of access and remediation cannot be verified from the available material.

hackernews · matteason · Dec 11, 08:17 · [Discussion](https://news.ycombinator.com/item?id=50850084)

**「Background」** Ethiopia’s e-visa system includes an administrative portal that immigration officers use to approve or deny applications. Applications contain passport and travel details.

**「Discussion」** One commenter argued that procurement rules can constrain government contractors’ choice of suppliers. Another argued that unpatched vulnerabilities remain available to foreign adversaries and that researchers should not necessarily face legal penalties for going public.

<details><summary>References</summary>
<ul>
<li><a href="https://eaton-works.com/2026/12/10/god-mode-at-the-border/">God Mode at the Border: Compromising Global Passport , Visa , and...</a></li>

</ul>
</details>

**Tags**: `#cybersecurity`, `#government systems`, `#immigration`, `#vulnerability disclosure`

---