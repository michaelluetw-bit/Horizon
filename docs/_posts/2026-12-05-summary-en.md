---
layout: default
title: "Horizon Summary: 2026-12-05 (EN)"
date: 2026-12-05
lang: en
---

> From 38 items, 10 important content pieces were selected

---

**Technology News**
1. [Chrome Plans to Stop Trusting P-256 CA Keys](#item-tech-news-1) ⭐️ 8.0/10
2. [Qwen Releases Qwen4-35B-A3B Multimodal Model Weights](#item-tech-news-2) ⭐️ 8.0/10
3. [Google Cloud user reports $76,000 Vertex AI bill and late alert](#item-tech-news-3) ⭐️ 7.0/10
4. [Report Alleges Banks Share Social Security Numbers With Reddit and X](#item-tech-news-4) ⭐️ 7.0/10
5. [Claims of an AI-rediscovered elliptic-curve attack remain speculative](#item-tech-news-5) ⭐️ 6.0/10
6. [CleanYourTV Targets Ads and Bloat on Android TV](#item-tech-news-6) ⭐️ 6.0/10
7. [Claude reportedly remains vulnerable to older jailbreaks](#item-tech-news-7) ⭐️ 6.0/10
8. [The search for eMudhra’s d=4 private key](#item-tech-news-8) ⭐️ 6.0/10
9. [Exploring an OS Without Threads Using the Actor Model](#item-tech-news-9) ⭐️ 6.0/10
10. [How Far Behind Are Open-Weight AI Models?](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Chrome Plans to Stop Trusting P-256 CA Keys](https://blog.google/security/keeping-https-connections-safe-in-chrome/) ⭐️ 8.0/10

Chrome intends to stop trusting certificate authority \(CA\) keys using ECDSA P-256 on March 15, 2027. Websites whose certificate chains depend on those keys may need replacement chains to avoid full-page warnings.

hackernews · arwt · Dec 4, 05:16 · [Discussion](https://news.ycombinator.com/item?id=50756729)

**「How certificate trust works」** HTTPS certificates establish a website’s identity through a chain of signatures linking its certificate to a trusted certificate authority. A CA’s signing key is distinct from the keys used to establish an encrypted connection.

**「Impact」** Website operators should check their certificate chains for affected CA keys and coordinate replacements with their certificate providers before the planned change.

**「Community discussion」** One commenter relayed an unverified claim that P-256 had been broken; the supplied material does not establish that claim. Others asked about compatibility with older servers and post-quantum key exchanges, which are distinct from CA keys.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.google/security/keeping-https-connections-safe-in-chrome/">Keeping HTTPS Connections Safe in Chrome</a></li>

</ul>
</details>

**Tags**: `#Chrome`, `#HTTPS`, `#certificate authorities`, `#cryptography`

---

<a id="item-tech-news-2"></a>
### [Qwen Releases Qwen4-35B-A3B Multimodal Model Weights](https://mp.weixin.qq.com/s/Mbuj_B5_cB-M-ZEtW_3_Ug) ⭐️ 8.0/10

The Qwen team released Qwen4-35B-A3B model weights on ModelScope and Hugging Face under the Apache 2.0 license, allowing developers to download, deploy and use them commercially. The multimodal mixture-of-experts model supports a one-million-token context and activates 3 billion parameters per inference; the team says a quantized version can run on a single GPU, but did not specify hardware requirements or provide benchmarks.

telegram · zaihuapd · Dec 4, 02:50

**「Background」** A mixture-of-experts model uses only a subset of its parameters to process each token, rather than activating the whole model. Quantization reduces the numerical precision of model weights and can lower memory requirements.

**Tags**: `#Qwen`, `#multimodal models`, `#mixture of experts`, `#open-weight models`

---

<a id="item-tech-news-3"></a>
### [Google Cloud user reports $76,000 Vertex AI bill and late alert](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) ⭐️ 7.0/10

A Google Cloud user says they received a $76,000 Vertex AI bill and were sent to collections after a budget alert described as a 20-minute alert fired 10 hours late. The account is anecdotal, and the available information does not establish why the alert was delayed.

hackernews · sheep1165 · Dec 4, 13:35 · [Discussion](https://news.ycombinator.com/item?id=50760520)

**「Background」** Budget alerts warn users about spending but do not themselves stop resources from incurring charges. Hard spending caps are a separate cost-control mechanism.

**「Impact」** Google Cloud users concerned about runaway costs can evaluate the generally available spend caps rather than relying solely on budget alerts, and check whether the caps apply to their workloads.

**「Community discussion」** One commenter argued that hard spending caps are preferable to budget alerts for preventing runaway costs. Another said GCP budget caps became generally available on October 30, 2026, and cover Vertex AI; that claim is not independently verified here.

<details><summary>References</summary>
<ul>
<li><a href="https://cloud.google.com/blog/topics/cost-management/google-cloud-spend-caps-now-generally-available">Google Cloud spend caps now generally available</a></li>

</ul>
</details>

**Tags**: `#Google Cloud`, `#Vertex AI`, `#cloud cost management`, `#budget alerts`

---

<a id="item-tech-news-4"></a>
### [Report Alleges Banks Share Social Security Numbers With Reddit and X](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) ⭐️ 7.0/10

A report alleges that US banks share Social Security number data with advertising platforms Reddit and X. The article was not available for review, so the banks involved, the scope of sharing and the technical details remain unverified.

hackernews · DeepLogin · Dec 4, 12:37 · [Discussion](https://news.ycombinator.com/item?id=50759957)

**「Tracking and hashing」** Advertising tracking scripts embedded in websites can transmit data to third-party platforms. Hashing does not necessarily anonymize a Social Security number: an unsalted hash can be matched against precomputed hashes of possible numbers.

**「Community discussion」** A commenter said hashed identifiers may be sent before users submit forms and argued that hashes of Social Security numbers can be reversed using precomputed lookups because the range of possible numbers is limited. The commenter said it was unclear whether a random salt was used, which would affect that assessment.

<details><summary>References</summary>
<ul>
<li><a href="https://www.yahoo.com/news/us/articles/researchers-u-banks-sent-social-154032453.html?fr=sycsrp_catchall">Researchers Say U.S. Banks Sent Social Security Numbers to ...</a></li>

</ul>
</details>

**Tags**: `#data privacy`, `#banking security`, `#advertising tracking`, `#hashing`

---

<a id="item-tech-news-5"></a>
### [Claims of an AI-rediscovered elliptic-curve attack remain speculative](https://an.dywa.ng/ecc.html) ⭐️ 6.0/10

A discussion asks whether AI rediscovered an elliptic-curve cryptography attack that the NSA knew about by 2015. The supplied material does not establish either that AI found such an attack or that the NSA knew of one.

hackernews · cbeuw · Dec 4, 16:00 · [Discussion](https://news.ycombinator.com/item?id=50762585)

**「Background」** The discussion centers on a discrepancy in security recommendations: elliptic-curve cryptography was singled out for 192 bits of security, while modular-exponentiation Diffie–Hellman and RSA were allowed 128 bits. Both elliptic-curve cryptography and modular-exponentiation Diffie–Hellman rely on the difficulty of discrete logarithms.

**「Discussion」** One commenter cited a conjecture that a faster elliptic-curve attack could explain preferences for larger curves; another argued that higher security requirements could simply reflect a precautionary margin. A third noted that the cited suggestion about NSA knowledge was explicitly speculative.

<details><summary>References</summary>
<ul>
<li><a href="https://an.dywa.ng/ecc.html">Did AI rediscover a cryptographic attack NSA had known since 2015 ?</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#elliptic-curve-cryptography`, `#artificial-intelligence`, `#security`

---

<a id="item-tech-news-6"></a>
### [CleanYourTV Targets Ads and Bloat on Android TV](https://cleanyour.tv/) ⭐️ 6.0/10

CleanYourTV aims to help users remove ads and bloat from Android TV and Google TV devices. The supplied material does not explain how it works or establish how effective it is.

hackernews · kls0e · Dec 4, 15:44 · [Discussion](https://news.ycombinator.com/item?id=50762368)

**「Background」** On Android TV and Google TV, a launcher provides the home screen, which can include ads. Replacing the launcher can change that interface without rooting the device.

**「Community discussion」** One commenter suggested Apps only mode as an alternative available on most Android TVs. Another described using Tailscale to connect a Google TV Streamer to ADB from a cloud Linux VM for custom app development.

<details><summary>References</summary>
<ul>
<li><a href="https://cleanyour.tv/">CleanYourTV : remove ads and bloat from Android TV and Google TV</a></li>

</ul>
</details>

**Tags**: `#Android TV`, `#Google TV`, `#ADB`, `#Device customization`

---

<a id="item-tech-news-7"></a>
### [Claude reportedly remains vulnerable to older jailbreaks](https://spectrum.ieee.org/anthropic-ipo-security) ⭐️ 6.0/10

Claude reportedly still falls for older jailbreak techniques designed to bypass its safeguards. The supplied material does not identify the exploits, affected model versions, or testing methods.

hackernews · speckx · Dec 4, 18:03 · [Discussion](https://news.ycombinator.com/item?id=50764475)

**「Background」** A jailbreak is a prompt designed to bypass an AI assistant’s safeguards and elicit a response it would otherwise refuse.

**「Discussion」** Commenters questioned whether refusal training can reliably prevent all jailbreaks. One argued that applications should assume models can be fooled and add safeguards such as approvals.

**Tags**: `#LLM security`, `#jailbreaks`, `#Claude`, `#AI safety`

---

<a id="item-tech-news-8"></a>
### [The search for eMudhra’s d=4 private key](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) ⭐️ 6.0/10

A blog post describes an attempt to find an eMudhra private key associated with d=4. The article text is unavailable, so the method, outcome and any security implications cannot be assessed.

hackernews · hannob · Dec 4, 09:15 · [Discussion](https://news.ycombinator.com/item?id=50758376)

**「Background」** ECDSA private keys are numbers used to derive public keys through elliptic-curve multiplication. If a private key has a very small value, an attacker can test candidate values against the public key rather than search the full key space.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html">How I almost found the eMudhra d = 4 Private Key - Hanno&#x27;s blog</a></li>

</ul>
</details>

**Tags**: `#cryptanalysis`, `#ECDSA`, `#private keys`, `#eMudhra`

---

<a id="item-tech-news-9"></a>
### [Exploring an OS Without Threads Using the Actor Model](https://www.timdbg.com/posts/dbgos-actor-model/) ⭐️ 6.0/10

An article explores operating-system design without threads, using the actor model and message passing. The article text was not supplied, so its implementation details and claims cannot be assessed.

hackernews · ingve · Dec 4, 09:34 · [Discussion](https://news.ycombinator.com/item?id=50758542)

**「Background」** The actor model organizes concurrent work into components that communicate by sending messages. It can support concurrency without the locks commonly used to coordinate access to shared state.

**「Community discussion」** One commenter questioned whether non-blocking message sends prevent the kinds of freezes associated with synchronous work, noting that actor systems may layer request-response calls on top. Another suggested transferring ownership of objects between actors to avoid copying while enforcing a single writer.

<details><summary>References</summary>
<ul>
<li><a href="https://www.timdbg.com/posts/dbgos-actor-model/">An OS with no threads - The Actor Model // TimDbg</a></li>

</ul>
</details>

**Tags**: `#operating systems`, `#actor model`, `#concurrency`, `#message passing`

---

<a id="item-tech-news-10"></a>
### [How Far Behind Are Open-Weight AI Models?](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 6.0/10

An article asks how open-weight AI models compare with proprietary models. The article’s analysis and evidence were not supplied, so its conclusions about the performance gap cannot be assessed.

hackernews · ModelForge · Dec 3, 16:22 · [Discussion](https://news.ycombinator.com/item?id=50748168)

**「Background」** Open-weight models make their trained parameters available for others to run, whereas proprietary models generally keep them private. One way to measure the gap is to compare when open-weight models reach benchmark scores previously achieved by proprietary models.

**「Community discussion」** One commenter argued that benchmark races can distract from practical use, noting that older models may be adequate for some tasks with the right guardrails. Another reported using Deepseek Flash 1017 through a US provider at low cost, citing cache hits as a condition for achieving 100 million tokens per dollar.

<details><summary>References</summary>
<ul>
<li><a href="https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html">How Far Behind Are Open - Weight Models? | Sebastian Raschka, PhD</a></li>

</ul>
</details>

**Tags**: `#open-weight models`, `#proprietary AI`, `#model benchmarks`, `#AI research`

---