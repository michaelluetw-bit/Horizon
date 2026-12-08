---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

> From 33 items, 10 important content pieces were selected

---

**Technology News**
1. [vLLM 0.35.0 expands model support and updates runtime defaults](#item-tech-news-1) ⭐️ 8.0/10
2. [Anthropic Trial Finds Claude Code Users Started More Projects, Not More Papers](#item-tech-news-2) ⭐️ 8.0/10
3. [Google releases Nano Banana 3 with object editing and custom styles](#item-tech-news-3) ⭐️ 7.0/10
4. [Cloudflare to Raise R2 Standard Storage Price in 2027](#item-tech-news-4) ⭐️ 7.0/10
5. [HashiCorp Issues Security Update on CI Systems](#item-tech-news-5) ⭐️ 7.0/10
6. [Cohere Transcribe 2 Gets a Live Transcription Web App](#item-tech-news-6) ⭐️ 7.0/10
7. [Financed iPhones in South Africa Can Be Restricted for Missed Payments](#item-tech-news-7) ⭐️ 7.0/10
8. [UK to set social media minimum age at 16 from May 2027](#item-tech-news-8) ⭐️ 7.0/10
9. [Microsoft releases Qwen 3.5-based Sico-GUI for Android app control](#item-tech-news-9) ⭐️ 7.0/10
10. [China reportedly approves first US-bound gallium shipment since 2023 controls](#item-tech-news-10) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [vLLM 0.35.0 expands model support and updates runtime defaults](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

vLLM 0.35.0 adds serving support for Kimi K3.1 Pro on NVIDIA Blackwell and AMD MI355X, Tencent HY4 and HY4 Flash, and Thinking Machines Inkling 2, among other models. It also adds speculative decoding options, a \`/health\_generate\` readiness endpoint, and security fixes. Release Docker images now default to Python 3.14 instead of 3.12; the default CUDA build moves to 13.2.1, and ROCm images and wheels move to ROCm 10.1.

github · khluu · Dec 8, 11:07

**「Background」** vLLM is an inference engine for serving language models on accelerators. Before this release, its Docker images defaulted to Python 3.12, and its default CUDA build used CUDA 13.0.

**「Upgrade considerations」** Operators should check runtime and model compatibility before upgrading: the release removes Mamba1 models and kernels, the \`lm-format-enforcer\` backend, and several other models and flags. Embedding and lm\_head LoRA are now opt-in, while the legacy gRPC server, API server, batch runner, and TorchAO backend are deprecated for removal in v0.37.0.

**Tags**: `#vLLM`, `#LLM inference`, `#model serving`, `#GPU acceleration`, `#speculative decoding`

---

<a id="item-tech-news-2"></a>
### [Anthropic Trial Finds Claude Code Users Started More Projects, Not More Papers](https://www.anthropic.com/research/social-science-rct) ⭐️ 8.0/10

Anthropic reports that social science researchers offered Claude Code started 14% more empirical projects than a control group after six months, but submitted or publicly released no significantly greater number of papers. Paper quality scores were comparable between the groups. In the randomized trial, 400 researchers who had not previously used coding agents received two months of free Claude Code access beginning in March. After the free period, 31% subscribed to Claude Max, compared with 14% in the control group.

telegram · zaihuapd · Dec 8, 05:07

**「Background」** Coding agents are AI tools that can write and modify code, including code used to analyze research data. Randomized controlled trials compare an intervention group with a control group to estimate the intervention’s effect.

**「Research bottlenecks」** The researchers identified data availability and writing as the main bottlenecks, suggesting that coding assistance alone may not increase paper output.

**Tags**: `#Claude Code`, `#randomized controlled trials`, `#AI coding agents`, `#research productivity`

---

<a id="item-tech-news-3"></a>
### [Google releases Nano Banana 3 with object editing and custom styles](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 7.0/10

Google has released Nano Banana 3, an image-generation model that can edit individual objects, use hexadecimal colors and specified fonts, and produce transparent backgrounds and custom styles. It is rolling out globally in the Gemini app, Google Search and other products; Google AI Pro and Ultra subscribers can also use it in Google Pics, Docs, Slides and Drive. Google claims improvements in multi-turn consistency, subject consistency and text rendering, but the supplied source does not provide benchmarks.

hackernews · ollin · Dec 8, 17:03 · [Discussion](https://news.ycombinator.com/item?id=50810966)

**「Background」** Horizon’s October 7 digest reported that Nano Banana 2.1 supported image editing and 4K image output, including poster text rendering. Google says Nano Banana 3 improves text rendering and consistency across multiple edits.

**「Community discussion」** One commenter reported getting a sensible zipper-merge traffic diagram, unlike results from previous models, though they were not certain Nano Banana 3 generated it. Another preferred generating images through code such as SVG or Blender scripts because the resulting assets are reproducible.

<details><summary>References</summary>
<ul>
<li><a href="https://deepmind.google/models/model-cards/nano-banana-2-1/">2026-10-07 — Google DeepMind 发布 Nano Banana 2.1 图像模型</a></li>

</ul>
</details>

**Tags**: `#image generation`, `#generative AI`, `#Google`, `#model releases`

---

<a id="item-tech-news-4"></a>
### [Cloudflare to Raise R2 Standard Storage Price in 2027](https://developers.cloudflare.com/changelog/post/2026-12-08-r2-pricing-update/) ⭐️ 7.0/10

Cloudflare plans to raise R2 standard storage pricing from $0.015 to $0.0185 per GB per month, an increase of about 23%. The new rate applies to new or renewed pay-as-you-go subscriptions from January 1, 2027; existing subscribers retain the old rate until March 15, 2027. Cloudflare attributed the change to rising hardware costs and said egress remains free and other R2 rates are unchanged.

hackernews · esnard · Dec 8, 15:11 · [Discussion](https://news.ycombinator.com/item?id=50809372)

**「Background」** Object storage services charge for storing data and may also charge egress fees when data is transferred out. Cloudflare’s R2 has offered storage without egress fees.

**「Customer impact」** Pay-as-you-go customers should account for higher standard storage costs when budgeting for 2027, with the effective date depending on their subscription status.

**「Community discussion」** One commenter argued that the increase may matter less for workloads that value free egress and Cloudflare CDN integration, while storage-price-sensitive users may prefer cheaper providers. Another requested a hard spending cap for R2 to help prevent surprise charges on small projects.

<details><summary>References</summary>
<ul>
<li><a href="https://developers.cloudflare.com/changelog/post/2026-12-08-r2-pricing-update/">Updates to R 2 pricing in 2027 · Changelog</a></li>

</ul>
</details>

**Tags**: `#Cloudflare R2`, `#object storage`, `#cloud pricing`, `#cloud infrastructure`

---

<a id="item-tech-news-5"></a>
### [HashiCorp Issues Security Update on CI Systems](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) ⭐️ 7.0/10

HashiCorp issued a security update concerning its continuous integration \(CI\) systems. The update’s details, affected systems, and customer impact are not available in the supplied source material.

hackernews · Arqu · Dec 8, 12:57 · [Discussion](https://news.ycombinator.com/item?id=50807594)

**「Background」** Continuous integration \(CI\) systems automate software builds and tests. Release-signing keys help users verify that distributed software comes from the expected publisher and has not been altered.

**「Community discussion」** A Gigasheet representative reported that their company had seen three of the same indicators during an incident over Thanksgiving and shared additional domains for HashiCorp to investigate. Another commenter linked to a separate report about stolen HashiCorp release keys, but its claims are not available for verification here.

**Tags**: `#HashiCorp`, `#CI security`, `#Software supply chain`, `#Incident response`

---

<a id="item-tech-news-6"></a>
### [Cohere Transcribe 2 Gets a Live Transcription Web App](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 7.0/10

Cohere released two Apache 2.0 speech-to-text models: the 4.32 GB Transcribe 2 and the 933 MB Nano variant. Simon Willison built a web app with Claude Opus 5.5 that transcribes uploaded audio or microphone recordings using either model, or compares both. The app also adds live transcription, which the models do not directly support, by detecting pauses and repeatedly processing a growing audio clip capped at 20 seconds.

rss · Simon Willison · Dec 7, 21:46

**「How live transcription works」** Transcribe 2 does not directly support live transcription. Willison’s app approximates it by reprocessing growing audio clips at pauses, up to 20 seconds, so earlier words may be revised as more context becomes available.

**「For users」** Users can try live transcription with either model, but displayed words may change as the app reprocesses audio with more context.

**Tags**: `#speech-to-text`, `#open-source models`, `#live transcription`, `#Cohere`

---

<a id="item-tech-news-7"></a>
### [Financed iPhones in South Africa Can Be Restricted for Missed Payments](https://support.apple.com/en-us/127036) ⭐️ 7.0/10

Apple says participating South African retailers can offer Managed Financing for iPhone 15 and newer models running iOS 27.2 or later. If a borrower misses payments, the lender can place the phone in a restricted mode that leaves only certain apps available, including Phone, Messages, Settings, App Store and Wallet. If the phone is erased before the financing agreement ends, reactivation requires a six-digit, one-time code from the lender.

telegram · zaihuapd · Dec 8, 02:47

**「How Managed Financing works」** Managed Financing ties an installment loan to the iPhone: the device is enrolled in the lender’s financing program before initial setup. The arrangement gives the lender certain controls over the device under the contract.

**Tags**: `#苹果`, `#iPhone`, `#设备管理`, `#消费金融`, `#南非`

---

<a id="item-tech-news-8"></a>
### [UK to set social media minimum age at 16 from May 2027](https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027) ⭐️ 7.0/10

The UK government says children under 16 will be barred from major social media platforms from May 26, 2027. Regulated platforms must use “highly effective” age verification or face fines of up to 10% of global turnover. The final list of covered platforms is due on May 7, 2027; the announcement names services including YouTube, X, Facebook, Instagram, TikTok and Snapchat, while instant messaging, online gaming and music streaming are exempt.

telegram · zaihuapd · Dec 8, 05:43

**「Background」** Age verification is used to check whether users meet a service’s age threshold. The government’s announcement concerns access to social media accounts, not all internet services.

<details><summary>References</summary>
<ul>
<li><a href="https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027">Childhood first : Government raises social media age to 16 from May ...</a></li>

</ul>
</details>

**Tags**: `#社交媒体`, `#年龄核验`, `#英国监管`, `#平台合规`

---

<a id="item-tech-news-9"></a>
### [Microsoft releases Qwen 3.5-based Sico-GUI for Android app control](https://www.ithome.com/1/038/385.htm) ⭐️ 7.0/10

Microsoft has released Sico-GUI, a local AI model based on Alibaba’s Qwen 3.5 that uses screenshots to navigate Android apps through taps, swipes and text input. The four versions range from 800 million to 9 billion parameters and are available free on Hugging Face under the MIT license, though running them on a physical device requires additional setup. In a reported test of 116 AndroidWorld tasks, the largest model completed 61.5% and the smallest 29%; the results have not been independently verified in the supplied source.

telegram · zaihuapd · Dec 8, 06:05

**「Background」** A GUI agent interprets an application’s interface and selects actions, such as taps or swipes, to carry out a user’s instructions.

**Tags**: `#本地 AI`, `#GUI 智能体`, `#安卓`, `#开源模型`, `#千问`

---

<a id="item-tech-news-10"></a>
### [China reportedly approves first US-bound gallium shipment since 2023 controls](https://www.reuters.com/world/china/china-approves-first-us-gallium-shipment-since-2023-sources-say-2026-12-08/) ⭐️ 7.0/10

China has approved its first gallium export to the United States since it imposed export controls in 2023, Reuters reported, citing three people familiar with the matter. Two sources said the shipment is under one metric ton and was approved around the time of the Trump-Xi meeting in Shenzhen last month. It is unclear whether any other shipments have been approved, and China’s commerce ministry did not respond to a request for comment. China effectively banned gallium exports to the United States in December 2024 and suspended the ban in November 2025, but export data show no gallium metal shipments to the United States since June 2023.

telegram · zaihuapd · Dec 8, 13:42

**「Background」** China effectively banned gallium exports to the US in December 2024 and suspended the ban in November 2025. Export data nevertheless showed no gallium metal shipments to the US since June 2023.

**Tags**: `#gallium`, `#semiconductor supply chain`, `#export controls`, `#US-China trade`

---