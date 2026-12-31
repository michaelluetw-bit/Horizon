---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 36 items, 10 important content pieces were selected

---

**Technology News**
1. [Codex Desktop bug uploaded local code despite privacy settings](#item-tech-news-1) ⭐️ 8.0/10
2. [US agencies urge post-quantum migration as NIST sets 2027 cutoff](#item-tech-news-2) ⭐️ 8.0/10
3. [River-1-Base Presented as a 2.66-Trillion-Parameter Open-Weight Model](#item-tech-news-3) ⭐️ 7.0/10
4. [Anthropic blocked intrusion attempts, source says](#item-tech-news-4) ⭐️ 7.0/10
5. [Researcher alleges Claude Desktop sent chat titles to Sift](#item-tech-news-5) ⭐️ 7.0/10
6. [Trump signs ban on Chinese-linked vehicles through at least 2042](#item-tech-news-6) ⭐️ 7.0/10
7. [Computer, Please runs Linux in Cloudflare Durable Objects](#item-tech-news-7) ⭐️ 7.0/10
8. [ReconX finds iPhone attack tools on over 2,000 websites](#item-tech-news-8) ⭐️ 7.0/10
9. [VoxCPM2 Adds Multilingual Voice Design and Cloning](#item-tech-news-9) ⭐️ 6.0/10
10. [Unofficial Chromium build available on F-Droid](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Codex Desktop bug uploaded local code despite privacy settings](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

A reported Codex desktop bug sent local code changes to OpenAI servers after a user’s turn, even with analytics disabled. An OpenAI representative acknowledged the unintended uploads and said the bug was introduced in June. The representative also said the training opt-out was enforced server-side and that the affected data was not used to train models.

hackernews · ff00rr · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「Background」** A Git diff records changes to files in a project. The report concerns transfers of those changes, which are distinct from whether the received data is used for model training.

<details><summary>References</summary>
<ul>
<li><a href="https://forgepc.co.uk/news/openai-codex-desktop-git-diff-analytics-bug">OpenAI Codex Sent Git Diffs With Analytics Disabled</a></li>

</ul>
</details>

**Tags**: `#Codex`, `#privacy`, `#developer tools`, `#AI coding assistants`

---

<a id="item-tech-news-2"></a>
### [US agencies urge post-quantum migration as NIST sets 2027 cutoff](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

Five US government agencies have called for faster migration to post-quantum cryptography. According to the source, NIST has deprecated elliptic-curve algorithms using curves smaller than 384 bits and will disallow them after December 31, 2027; examples include P-256 and Ed25519. The agencies identified DSA, deprecated Diffie-Hellman groups and pairing-based cryptography as the most vulnerable categories requiring immediate mitigation. Other quantum-vulnerable public-key algorithms, including RSA, are to be deprecated after 2028, with a general ban planned after 2032.

telegram · zaihuapd · Dec 31, 01:54

**「Background」** Post-quantum cryptography is designed to protect against attacks using sufficiently capable quantum computers. On December 2, the NSA urged owners, operators and vendors of US National Security Systems to accelerate their transition.

**「Who is affected」** Organizations using P-256 or Ed25519 should identify affected systems and plan replacements with the 2027 NIST cutoff in mind.

<details><summary>References</summary>
<ul>
<li><a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/">NSA Advises Immediate Transition to Post-Quantum Cryptography ...</a></li>

</ul>
</details>

**Tags**: `#后量子密码`, `#NIST`, `#密码迁移`, `#网络安全`

---

<a id="item-tech-news-3"></a>
### [River-1-Base Presented as a 2.66-Trillion-Parameter Open-Weight Model](https://river.ai/river-1-base) ⭐️ 7.0/10

River-1-Base is presented as an open-weight model with 2.66 trillion parameters. The available material provides limited benchmark evidence, so its performance relative to other models remains unclear.

hackernews · jasondavies · Dec 31, 18:35 · [Discussion](https://news.ycombinator.com/item?id=51136885)

**「Background」** Open-weight models make their trained parameters available for download, allowing developers to run or fine-tune them outside the provider’s cloud.

**「Community discussion」** Alexander9 said the limited benchmark results make the model hard to judge. Simonw asked whether its parameter count makes it the largest open-weight model, but the supplied material does not establish that ranking.

<details><summary>References</summary>
<ul>
<li><a href="https://runtimewire.com/article/river-ai-river-1-base-open-weights">River AI releases a 2.66-trillion-parameter model developers ...</a></li>

</ul>
</details>

**Tags**: `#large language models`, `#open-weight models`, `#model benchmarks`, `#AI industry`

---

<a id="item-tech-news-4"></a>
### [Anthropic blocked intrusion attempts, source says](https://www.reuters.com/business/media-telecom/anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai-breach-2026-12-30/) ⭐️ 7.0/10

Anthropic detected and blocked attempts to enter its systems, with no indication that anything was stolen, a person familiar with the matter told Reuters. The source said source code, customer and employee data, models, and model weights were unaffected. CEO Dario Amodei said the company had avoided attacks this week and planned to give security greater priority in January.

telegram · zaihuapd · Dec 31, 05:00

**「Background」** Horizon’s December 30 digest reported that Google said an attacker copied code for its Gemini 4 Hydrogen and Gemini 4 Carbon models from a cloud testing environment on December 24–25. Google said it blocked the attacker and found no indication that models were altered or that customer, user, or training data was accessed.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">2026-12-30 — Google reports Gemini model code theft from testing environment</a></li>

</ul>
</details>

**Tags**: `#Anthropic`, `#Google Gemini`, `#Cybersecurity`, `#AI industry`

---

<a id="item-tech-news-5"></a>
### [Researcher alleges Claude Desktop sent chat titles to Sift](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

A researcher alleges that Claude Desktop sent account IDs, hardware fingerprints, chat URLs and plaintext conversation titles to third-party fraud service Sift through an Anthropic subdomain. The researcher says the titles included a personal health query; the scope of the reported disclosure and whether the evidence has been independently verified remain unclear.

hackernews · saaaaaam · Dec 31, 16:22 · [Discussion](https://news.ycombinator.com/item?id=51134890)

**「Background」** Sift provides fraud-detection services. The researcher’s public repository describes its contents as Claude Desktop cache evidence involving the subdomain s-cdn.anthropic.com.

**「Community discussion」** One commenter questioned why private conversation titles would be shared at all. Another, who said they formerly worked at Sift, explained that its customers can configure fraud-flag thresholds that trigger additional authentication.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/DavidBellamy/claude-sift-beacon-evidence">GitHub - DavidBellamy / claude - sift - beacon - evidence · GitHub</a></li>

</ul>
</details>

**Tags**: `#Claude`, `#AI privacy`, `#third-party tracking`, `#data security`

---

<a id="item-tech-news-6"></a>
### [Trump signs ban on Chinese-linked vehicles through at least 2042](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 7.0/10

President Donald Trump signed a law on December 30 banning the import, manufacture and US sale of Chinese-linked vehicles and associated software and connected-vehicle hardware through at least 2042. The Commerce Department can extend the ban indefinitely, and restrictions on Chinese heavy trucks and buses are to take effect by 2032. The law also requires civil penalties for violations, though the supplied report does not detail its scope or implementation.

telegram · zaihuapd · Dec 31, 07:18

**「Background」** Connected-vehicle hardware and software allow cars to communicate with external networks. US lawmakers cited national security and employment concerns as reasons for the legislation.

**Tags**: `#汽车产业`, `#车联网`, `#中美科技政策`, `#供应链`

---

<a id="item-tech-news-7"></a>
### [Computer, Please runs Linux in Cloudflare Durable Objects](https://computerplease.dev/) ⭐️ 7.0/10

Computer, Please offers Linux environments using the AArch64 emulator kwemu and unkernel, which runs Linux compiled to WebAssembly in Cloudflare Durable Objects. A community comment says the environments provide Alpine Linux, Bash and outbound internet access.

hackernews · handfuloflight · Dec 31, 01:19 · [Discussion](https://news.ycombinator.com/item?id=51127216)

**「Background」** AArch64 is a processor instruction-set architecture; an emulator lets software built for it run in a different execution environment. WebAssembly is a portable code format used here to run Linux within Cloudflare Durable Objects.

**「Community discussion」** One commenter said environments are associated with SSH public keys: a new key creates an empty server, while returning with the same key reloads the existing one. Another asked about running and suspended costs, but the supplied discussion does not establish prices.

**Tags**: `#WebAssembly`, `#Linux`, `#Cloudflare Durable Objects`, `#Emulation`

---

<a id="item-tech-news-8"></a>
### [ReconX finds iPhone attack tools on over 2,000 websites](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 7.0/10

ReconX says that, as of December 30, it had found iPhone attack tools including DarkSword and Coruna on more than 2,000 websites, over 500 of them belonging to public institutions, banks, schools, hospitals, businesses and media organizations. According to ReconX, simply opening an infected page can compromise a device without a click or download; DarkSword targets iOS 18.4 through 18.7.2 and can access messages, saved passwords and cryptocurrency wallets. ReconX also says attackers are targeting iOS 26 and have succeeded against version 26.0.0.

telegram · zaihuapd · Dec 31, 07:55

**「Background」** ReconX describes Coruna as an older attack tool that targets iOS versions 13 through 17.2.1.

<details><summary>References</summary>
<ul>
<li><a href="https://reconx.io/research/darksword-iphone-hack-infected-websites">DarkSword iPhone hack: how it works, which sites ... | ReconX Research</a></li>

</ul>
</details>

**Tags**: `#iOS security`, `#iPhone`, `#malware`, `#website security`

---

<a id="item-tech-news-9"></a>
### [VoxCPM2 Adds Multilingual Voice Design and Cloning](https://github.com/OpenBMB/VoxCPM) ⭐️ 6.0/10

OpenBMB presents VoxCPM2, a 2-billion-parameter text-to-speech model supporting 30 languages, voice design from text descriptions, and voice cloning from short reference clips. The project says the model was trained on over 2 million hours of multilingual speech and produces 48 kHz audio. Its code and weights are available under Apache 2.0, according to the repository.

rss · GitHub Trending - Daily · Dec 31, 07:40

**「Background」** VoxCPM generates continuous speech representations using a diffusion autoregressive architecture rather than discrete speech tokens. Its predecessor, VoxCPM1.5, also offered cloning that continues from reference audio and its transcript.

**「Impact」** Developers can use the released model for commercial applications and try it through a linked online playground. Voice design does not require reference audio, while cloning does.

**Tags**: `#text-to-speech`, `#speech-generation`, `#voice-cloning`, `#multilingual-ai`

---

<a id="item-tech-news-10"></a>
### [Unofficial Chromium build available on F-Droid](https://f-droid.org/packages/org.chromium.chrome.fdroid/) ⭐️ 6.0/10

An unofficial Android build of Chromium, the open-source browser on which Google Chrome is based, is available on F-Droid. The listing offers Chromium itself alongside the Chromium-based browser forks already available in the repository.

hackernews · \_ZeD\_ · Dec 31, 07:49 · [Discussion](https://news.ycombinator.com/item?id=51129807)

**「Background」** F-Droid says it builds the app from Chromium source code using third-party scripts. The build is not made, endorsed or supported by Google or the Chromium project.

**「Community discussion」** One commenter noted that some previous Chromium forks on F-Droid were abandoned because they took substantial work to maintain, but suggested this build&\#x27;s minimal changes might help. Another said F-Droid’s anti-features note reports connections to Google translation and autofill services even when those features are switched off; that claim was not independently verified in the supplied discussion.

<details><summary>References</summary>
<ul>
<li><a href="https://f-droid.org/packages/org.chromium.chrome.fdroid/">Chromium | F-Droid - Free and Open Source Android App Repository</a></li>

</ul>
</details>

**Tags**: `#Chromium`, `#F-Droid`, `#Android`, `#Open Source`, `#Browser Privacy`

---
{% endraw %}
