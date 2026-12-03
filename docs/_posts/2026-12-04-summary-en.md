---
layout: default
title: "Horizon Summary: 2026-12-04 (EN)"
date: 2026-12-04
lang: en
---

> From 33 items, 10 important content pieces were selected

---

**Technology News**
1. [Anthropic Offers On-Premises Claude Through AWS AI Factories](#item-tech-news-1) ⭐️ 8.0/10
2. [Prelude Releases Open 9B European Language Model](#item-tech-news-2) ⭐️ 7.0/10
3. [Cloudflare plans full post-quantum transition in 2027](#item-tech-news-3) ⭐️ 7.0/10
4. [MiniMax M4 launches on MiniMax Code](#item-tech-news-4) ⭐️ 7.0/10
5. [Eight Tech Companies Endorse Faster Post-Quantum Migration](#item-tech-news-5) ⭐️ 7.0/10
6. [Alien Chat Developers’ Convictions Changed on Appeal](#item-tech-news-6) ⭐️ 7.0/10
7. [China Proposes Humanoid Robot Rules Against Emotional Dependence](#item-tech-news-7) ⭐️ 7.0/10
8. [DeepSeek sets three risk tiers for releasing model weights](#item-tech-news-8) ⭐️ 7.0/10
9. [How Far Behind Are Open-Weight Models?](#item-tech-news-9) ⭐️ 6.0/10
10. [misa77 Claims Faster Decompression Than zstd](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Anthropic Offers On-Premises Claude Through AWS AI Factories](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.0/10

Anthropic says enterprises in approved regions can now run Claude in their own data centers through AWS AI Factories and access the model via Amazon Bedrock. AWS builds and operates the dedicated infrastructure, while customers provide the facility, power and cooling. According to Anthropic, inference runs locally and inputs and outputs remain in the data center.

telegram · zaihuapd · Dec 3, 07:00

**「Background」** On-premises AI inference runs a model on infrastructure in a customer’s own data center, rather than sending inputs to a remote cloud region. The infrastructure can still be operated by a provider rather than the customer.

**「Impact」** The option gives eligible enterprises a way to use Claude while keeping inference inputs and outputs on-site, but it requires AWS-managed infrastructure and is limited to approved regions.

**Tags**: `#Anthropic Claude`, `#AWS AI Factories`, `#本地部署`, `#数据驻留`

---

<a id="item-tech-news-2"></a>
### [Prelude Releases Open 9B European Language Model](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 7.0/10

Prelude is a European 9B-parameter language model released as a base model, with an instruction-tuned version still pending, according to a community commenter. The commenter reports that the release includes training data and code, intermediate checkpoints, training logs and evaluation results under Apache 2.0; the supplied material does not establish the model’s performance.

hackernews · magru · Dec 3, 17:32 · [Discussion](https://news.ycombinator.com/item?id=50749376)

**「Background」** A base language model is trained to predict text; instruction tuning is a subsequent stage that adapts it to follow user requests. Intermediate checkpoints capture model weights at points during training, allowing researchers to examine how a model develops.

**Tags**: `#large language models`, `#open source`, `#model training`, `#European AI`

---

<a id="item-tech-news-3"></a>
### [Cloudflare plans full post-quantum transition in 2027](https://blog.cloudflare.com/project-quantum-leap/) ⭐️ 7.0/10

Cloudflare plans to become fully post-quantum in 2027. The supplied material does not specify which systems or cryptographic algorithms are covered, or how the transition will be implemented.

hackernews · jupenur · Dec 3, 12:26 · [Discussion](https://news.ycombinator.com/item?id=50744609)

**「Background」** Post-quantum cryptography uses algorithms designed to resist attacks from both classical and quantum computers, though it does not guarantee immunity to future cryptanalysis. Cloudflare says its previous target for becoming fully post-quantum was 2029.

**「Community discussion」** Some commenters questioned whether post-quantum algorithms address potential advances in AI-assisted cryptanalysis, while another urged scrutiny of cryptographic standardization. One commenter supported the effort but cautioned that organizations outside Cloudflare would still need to address their own security.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.cloudflare.com/project-quantum-leap/">Cloudflare will be fully post-quantum in 2027 | Cloudflare Blog</a></li>

</ul>
</details>

**Tags**: `#post-quantum cryptography`, `#Cloudflare`, `#network security`, `#cryptographic standards`

---

<a id="item-tech-news-4"></a>
### [MiniMax M4 launches on MiniMax Code](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 7.0/10

MiniMax M4 is available on MiniMax Code, though its model weights have not yet been published. The native multimodal mixture-of-experts model has 2.74 trillion total parameters, activates 66 billion per token, and supports a 1 million-token context window. Its API costs $0.80 per million input tokens, $3.10 per million output tokens, and $0.05 per million prompt-cache read tokens. MiniMax claims M4 achieves decoding throughput of 1,589 tokens per second per Huawei 950DT chip at 100 tokens per second per user; that performance claim has not been independently verified here.

hackernews · cmrdporcupine · Dec 3, 15:52 · [Discussion](https://news.ycombinator.com/item?id=50747624)

**「Background」** A mixture-of-experts model activates only a subset of its parameters for each token, so its active-parameter count can be much smaller than its total parameter count.

**「Impact」** Developers who want to self-host M4 will have to wait for the model weights, which have not yet been published.

**「Community discussion」** One commenter reported testing M4’s reasoning levels through OpenRouter and said high used more reasoning tokens than xhigh, while the other levels followed expectations. Another cautioned that, in their experience, MiniMax M2 and M3 performed worse in real-world coding than their benchmark results suggested.

**Tags**: `#large language models`, `#model inference`, `#AI hardware`, `#reinforcement learning`

---

<a id="item-tech-news-5"></a>
### [Eight Tech Companies Endorse Faster Post-Quantum Migration](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) ⭐️ 7.0/10

Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle jointly endorsed accelerated adoption of algorithms in NIST’s post-quantum cryptography standards. The companies said they are working to support organizations and governments in implementing the transition across the internet.

telegram · zaihuapd · Dec 3, 04:50

**「Background」** Post-quantum cryptography is designed to resist attacks by quantum computers, which could undermine widely used public-key algorithms. The NSA recently advised national security system operators to inventory their cryptographic assets and accelerate migration, including upgrading to TLS 1.3.

**「Guidance for operators」** The source reports that a December 1 NSA advisory urges national security system operators to inventory cryptographic assets, upgrade TLS to version 1.3 and enable compliant configurations. Cryptographic engineer Filippo Valsorda interprets the advisory as excluding P-256 and Ed25519, allowing RSA 3072 and P-384 only as transitional choices, and targeting ML-DSA and ML-KEM for migration.

**Tags**: `#post-quantum cryptography`, `#cybersecurity`, `#NIST standards`, `#TLS`

---

<a id="item-tech-news-6"></a>
### [Alien Chat Developers’ Convictions Changed on Appeal](https://mp.weixin.qq.com/s/4Dc6s7GWG5n-ZUs_Sg4V8g) ⭐️ 7.0/10

The Shanghai First Intermediate People’s Court upheld sentences of four years and 18 months for two Alien Chat developers or operators, while changing their convictions to producing and distributing obscene materials for profit. The AI companion app had attracted criminal scrutiny because many users engaged in sexually explicit chats with its AI agents. In September 2025, the trial court had imposed the same sentences for producing obscene materials for profit.

telegram · zaihuapd · Dec 3, 10:33

**「Background」** The case arose from sexually explicit conversations between users and AI characters in the Alien Chat companion app. In September 2025, a trial court convicted the two defendants of producing obscene materials for profit; their appeal was heard in January 2026.

**「Impact」** The ruling shows that operators of an AI companion app in China can face criminal liability in connection with sexually explicit user interactions, although the report gives little detail about the court’s reasoning.

<details><summary>References</summary>
<ul>
<li><a href="https://news.qq.com/rain/a/20260114A05PQ700">AI...</a></li>

</ul>
</details>

**Tags**: `#AI regulation`, `#developer liability`, `#China`, `#AI companions`, `#content moderation`

---

<a id="item-tech-news-7"></a>
### [China Proposes Humanoid Robot Rules Against Emotional Dependence](https://app.xinhuanet.com/news/article.html?articleId=202612027f09109049264d8aaa8a5003807d8d86) ⭐️ 7.0/10

China’s Ministry of Industry and Information Technology plans to seek public comment on a mandatory national ethics standard for humanoid robots. The proposal would prohibit robots from inducing emotional dependence and would require them to identify themselves as robots continuously while switched on. It would also require explicit prior confirmation for intimate physical contact, a one-click way to disable emotional mode, encrypted storage of biometric data, and irreversible deletion of all data when a robot is scrapped.

telegram · zaihuapd · Dec 3, 13:04

**「Background」** Humanoid robots can be designed for emotional companionship, raising questions about user attachment and consent in human–robot interactions.

**「Impact」** If adopted as proposed, the standard would affect how humanoid robots are designed and deployed in China, including their emotional interaction features and data handling throughout their lifecycle. The source does not say when the rules would take effect.

**Tags**: `#humanoid robotics`, `#AI regulation`, `#robot ethics`, `#data privacy`

---

<a id="item-tech-news-8"></a>
### [DeepSeek sets three risk tiers for releasing model weights](https://fe-static.deepseek.com/chat/transparency/a683d4a380e91fbd5582f08ac33b1afc314e51b3d335c5bdf1827cf536498e18.pdf) ⭐️ 7.0/10

DeepSeek’s AI systemic risk management policy summary sets out separate assessments for open-weight releases and web or API services, using levels L1 through L3 across four risk areas. All models proposed for open release must be evaluated with service-layer protections disabled: L1 weights may be released publicly, while L2 and above require ethics committee approval. For L3 models that reach or exceed the frontier in a relevant area, a documented red-line analysis must also establish a sufficient safety margin between residual risk and the red line.

telegram · zaihuapd · Dec 3, 14:18

**「Background」** Open-weight models make their learned parameters available for others to run independently. Those copies do not necessarily operate behind the provider’s service-layer safeguards, so DeepSeek assesses weight releases separately from its hosted services.

**Tags**: `#DeepSeek`, `#AI安全`, `#模型权重开放`, `#风险治理`

---

<a id="item-tech-news-9"></a>
### [How Far Behind Are Open-Weight Models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 6.0/10

The article examines how far open-weight AI models lag behind proprietary models. Its evidence and conclusions were not supplied, so no specific performance gap can be assessed.

hackernews · ModelForge · Dec 3, 16:22 · [Discussion](https://news.ycombinator.com/item?id=50748168)

**「Background」** Open-weight models make their learned parameters available, allowing users to run or adapt them themselves. Proprietary models typically keep those parameters private and may be accessible through hosted services; open weights do not necessarily mean the training data or code is public.

**「Community discussion」** One commenter argued that benchmark races matter less than whether a model is adequate for a particular task. Another reported using Deepseek Flash through a US provider at low cost, while turning to Kimi or GLM for harder tasks.

**Tags**: `#open-weight models`, `#large language models`, `#AI benchmarks`, `#proprietary AI`

---

<a id="item-tech-news-10"></a>
### [misa77 Claims Faster Decompression Than zstd](https://github.com/welcome-to-the-sunny-side/misa77/tree/main) ⭐️ 6.0/10

The misa77 compression project claims up to three times faster decompression than zstd, with better compression ratios. The supplied material does not include benchmark results or test conditions to verify that claim.

hackernews · nonadhocproblem · Dec 3, 08:07 · [Discussion](https://news.ycombinator.com/item?id=50742379)

**「Background」** Zstandard \(zstd\) is a lossless compression algorithm with adjustable settings that trade compression speed for smaller output. Compression and decompression speeds are separate measures, so gains in one do not necessarily imply gains in the other.

**「Community discussion」** One commenter reported a compression-speed tradeoff: on an AMD system using lzbench, they said zstd at level 2 compressed at 350 MB/s, compared with roughly 10 MB/s for misa77 at a similar ratio.

<details><summary>References</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Zstd">zstd - Wikipedia</a></li>
<li><a href="https://github.com/meta/zstd">GitHub - meta/ zstd : Zstandard - Fast real-time compression algorithm</a></li>

</ul>
</details>

**Tags**: `#compression`, `#zstd`, `#performance`, `#benchmarks`

---