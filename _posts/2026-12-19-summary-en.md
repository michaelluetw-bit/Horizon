---
layout: default
title: "Horizon Summary: 2026-12-19 (EN)"
date: 2026-12-19
lang: en
---

> From 41 items, 10 important content pieces were selected

---

**Technology News**
1. [Keycloak Authentication Bypass and Account Takeover Reported](#item-tech-news-1) ⭐️ 8.0/10
2. [OpenAI introduces GPT-Live-1.2 with full-duplex video](#item-tech-news-2) ⭐️ 7.0/10
3. [NoModem Claims LTE on an ESP32-S3 Without a Modem or SIM](#item-tech-news-3) ⭐️ 7.0/10
4. [AI Benchmark Errors Prompt Debate Over Evaluation Reliability](#item-tech-news-4) ⭐️ 7.0/10
5. [Libjpeg-Turbo Maintainer Calls for Corporate Support](#item-tech-news-5) ⭐️ 7.0/10
6. [Magnolia Introduced as a Free European Post-Quantum CA](#item-tech-news-6) ⭐️ 7.0/10
7. [Germany approves ISP retention of IP addresses](#item-tech-news-7) ⭐️ 7.0/10
8. [Nvidia Proposes Overseas Server Ownership and Revenue Sharing](#item-tech-news-8) ⭐️ 7.0/10
9. [Huawei targets over 2 million AI chip shipments in 2027](#item-tech-news-9) ⭐️ 7.0/10
10. [Nvidia Reportedly Asks Cloud Providers to Vet Downstream Chip Users](#item-tech-news-10) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Keycloak Authentication Bypass and Account Takeover Reported](https://nvd.nist.gov/vuln/detail/cve-2026-127227) ⭐️ 8.0/10

A reported Keycloak vulnerability, CVE-2026-127227, may allow authentication bypass and account takeover. The supplied material does not establish affected versions, exploitation conditions, or whether a fix is available.

hackernews · mahmoudimus · Dec 17, 20:44 · [Discussion](https://news.ycombinator.com/item?id=50942394)

**「Background」** Keycloak can broker logins through an external identity provider, using an authentication session to track progress through the login flow.

**「Community discussion」** One commenter reported that upgrading from an old Keycloak version could take hours and make Keycloak unavailable while indexing a large EVENT\_ENTITY table. The report is not established as specific to an upgrade addressing this vulnerability.

<details><summary>References</summary>
<ul>
<li><a href="https://cert.europa.eu/publications/security-advisories/2026-029/pdf">Critical Vulnerability in Keycloak 2026-12-17 - cert.europa.eu</a></li>

</ul>
</details>

**Tags**: `#Keycloak`, `#authentication`, `#security vulnerabilities`, `#identity management`

---

<a id="item-tech-news-2"></a>
### [OpenAI introduces GPT-Live-1.2 with full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.0/10

OpenAI announced GPT-Live-1.2 with full-duplex video, though the announcement text was not available for review. A supplied Telegram post says ChatGPT supports live camera video and screen sharing on iOS and Android, and that developers can access the model and video features through the API. The post says Plus, Pro, Business and Enterprise users default to GPT-Live-1.2, while Free and Go users default to GPT-Live-1.2 Quip.

hackernews · ilkkao · Dec 18, 16:04 · [Discussion](https://news.ycombinator.com/item?id=50953208)

**「Background」** Full-duplex communication allows information to flow in both directions at once, rather than requiring participants to take turns. For a voice assistant, this means listening and responding can overlap.

**「Discussion」** One commenter reported connecting GPT-Live-1.2 to a PlayStation 5 gaming assistant using an H.264 video stream, replacing an approach that extracted frames from recordings. Another said OpenAI’s newer audio models felt less natural in conversation, although that observation was not specific to GPT-Live-1.2.

**Tags**: `#multimodal AI`, `#real-time video`, `#OpenAI`, `#AI agents`

---

<a id="item-tech-news-3"></a>
### [NoModem Claims LTE on an ESP32-S3 Without a Modem or SIM](https://github.com/jonathanmuller/NoModem) ⭐️ 7.0/10

NoModem is a project that claims to enable LTE connectivity on a $5 ESP32-S3 without a dedicated modem chip or SIM card. The available details do not establish its capabilities or suitability for use on real cellular networks.

hackernews · goodburb · Dec 18, 05:40 · [Discussion](https://news.ycombinator.com/item?id=50947421)

**「Background」** Connecting an ESP32 to a cellular network typically requires an external LTE modem and a SIM. A SoftSIM stores a SIM profile in software rather than on a physical card.

**「Community discussion」** Commenters questioned whether the approach would be practical or legal outside a lab, citing testing costs and possible network disruption. Others speculated about security and location-tracking uses, but those claims were not established by the supplied evidence.

<details><summary>References</summary>
<ul>
<li><a href="https://blog.adafruit.com/2026/12/18/nomodem-lte-on-a-5-esp32-s3-no-modem-chip-no-sim-card/">NoModem, LTE on a $5 ESP32-S3, no modem chip &amp; no SIM card</a></li>
<li><a href="https://circuitdigest.com/news/nomodem-turns-a-5-esp32-s3-into-a-working-4g-lte-cellular-modem-with-no-sim-card">NoModem Turns a $5 ESP32-S3 Into a Working 4G LTE Cellular ...</a></li>

</ul>
</details>

**Tags**: `#ESP32`, `#LTE`, `#embedded systems`, `#wireless security`

---

<a id="item-tech-news-4"></a>
### [AI Benchmark Errors Prompt Debate Over Evaluation Reliability](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

An article on AI benchmark errors prompted discussion about how reliably benchmarks measure model performance. The article’s content was not supplied, so its specific evidence and conclusions cannot be assessed.

hackernews · matt\_d · Dec 18, 08:44 · [Discussion](https://news.ycombinator.com/item?id=50948647)

**「Background」** AI benchmarks use common test tasks to compare models, while product evaluations assess performance on tasks relevant to a particular application. The article distinguishes the use of public benchmarks in research from using them instead of product evaluations for business decisions.

**「Discussion」** One commenter argued that coding benchmarks can reward solutions that merely pass visible tests, while hidden tests may penalize otherwise correct solutions over interface details. Another proposed comparing score variation across repeated runs with differences among models and questions as a signal-to-noise measure of benchmark reliability.

<details><summary>References</summary>
<ul>
<li><a href="https://hamel.dev/blog/posts/benchmarks/">Lies , Damned Lies , and AI Benchmarks – Hamel’s Blog</a></li>

</ul>
</details>

**Tags**: `#AI benchmarks`, `#model evaluation`, `#coding benchmarks`, `#measurement reliability`

---

<a id="item-tech-news-5"></a>
### [Libjpeg-Turbo Maintainer Calls for Corporate Support](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) ⭐️ 7.0/10

A libjpeg-turbo maintainer is calling on companies that benefit from the JPEG library to consider supporting its maintenance. The maintainer says they have 17 years of experience with the codebase; the available excerpts do not establish a specific plan for the project’s future.

hackernews · Y-bar · Dec 18, 14:18 · [Discussion](https://news.ycombinator.com/item?id=50951802)

**「Background」** libjpeg-turbo is a JPEG image codec that uses SIMD instructions on common CPU architectures to accelerate image compression and decompression. The project provides the software free of charge and asks beneficiaries to consider sponsoring its continued development.

**「Discussion」** Commenters proposed funding approaches including vetted contributions, company fees, and paid access to tests and benchmarks. One commenter also disputed the maintainer’s statement that browser developers had not submitted a security report in years, saying they had made such a report in 2024; that account is unverified.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/libjpeg-turbo/libjpeg-turbo">GitHub - libjpeg-turbo/libjpeg-turbo: Main libjpeg-turbo ...</a></li>
<li><a href="https://www.libjpeg-turbo.org/">libjpeg-turbo | Main / libjpeg-turbo</a></li>

</ul>
</details>

**Tags**: `#libjpeg-turbo`, `#open-source sustainability`, `#software maintenance`, `#JPEG`

---

<a id="item-tech-news-6"></a>
### [Magnolia Introduced as a Free European Post-Quantum CA](https://blog.magnolia-ca.eu/hello/) ⭐️ 7.0/10

Magnolia is presented as a free post-quantum certificate authority operated in Europe. The available material does not establish whether it is issuing certificates, which clients trust them, or how it is implemented.

hackernews · toomuchtodo · Dec 17, 20:30 · [Discussion](https://news.ycombinator.com/item?id=50942178)

**「Background」** Certificate authorities issue certificates that bind public keys to identities, helping clients authenticate servers. Post-quantum cryptography uses algorithms designed to resist attacks by both conventional and sufficiently powerful quantum computers.

**「Community discussion」** A TLS certificate automation provider expressed interest in testing Merkle Tree Certificates and ML-DSA certificates, while anticipating compatibility difficulties for appliances and other non-webserver workloads. Other commenters asked whether Magnolia would support free S/MIME certificates; the supplied discussion does not answer that question.

**Tags**: `#post-quantum cryptography`, `#certificate authorities`, `#TLS`, `#certificate automation`

---

<a id="item-tech-news-7"></a>
### [Germany approves ISP retention of IP addresses](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) ⭐️ 7.0/10

Germany has approved a measure for internet service providers to retain IP addresses, according to the item’s headline. The available material does not establish the retention period, scope, or final legal status of the measure.

hackernews · ratio53 · Dec 18, 11:30 · [Discussion](https://news.ycombinator.com/item?id=50950000)

**「Background」** ISP records can link an IP address assigned at a particular time to a subscriber. The Bundestag previously considered the government’s IP address retention bill in June 2026.

**「Discussion」** One commenter argued that blanket retention could face a challenge under EU law. Another said the decision received less media attention than earlier German data-retention proposals.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bundestag.de/dokumente/textarchiv/2026/kw26-de-ip-adressen-1191866">Einführung einer IP - Adressspeicherung ... - Deutscher Bundestag</a></li>

</ul>
</details>

**Tags**: `#Data retention`, `#Internet privacy`, `#ISP regulation`, `#Germany`, `#EU law`

---

<a id="item-tech-news-8"></a>
### [Nvidia Proposes Overseas Server Ownership and Revenue Sharing](https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers?srnd=phx-technology) ⭐️ 7.0/10

Nvidia has begun proposing terms under which it would retain ownership of servers in data centers outside the United States and share revenue with cloud providers, Bloomberg reported, citing people familiar with the matter. Nvidia wants providers to make multiyear commitments to use its latest Vera Rubin 200 chips, with the revenue split tied to customer prices, typically charged per GPU-hour. The report describes a proposal; its final terms and implementation remain unclear.

telegram · zaihuapd · Dec 18, 05:00

**「Background」** Horizon’s August 24 digest reported that Nvidia had notified major customers of AI server price increases exceeding 15% because of rising memory chip costs; affected systems included Vera Rubin servers.

<details><summary>References</summary>
<ul>
<li><a href="https://www.bloomberg.com/news/articles/2026-08-22/nvidia-customers-notified-about-ai-related-price-hikes-above-15">2026-08-24 — 英伟达通知大客户 AI 服务器涨价，涨幅普遍超 15%</a></li>

</ul>
</details>

**Tags**: `#英伟达`, `#云计算`, `#GPU`, `#收入分成`

---

<a id="item-tech-news-9"></a>
### [Huawei targets over 2 million AI chip shipments in 2027](https://www.reuters.com/world/china/huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal-2026-12-18/) ⭐️ 7.0/10

Huawei has told suppliers it aims to ship more than 2 million AI chips in 2027, roughly double this year’s volume, Reuters reported, citing three people familiar with the matter. The figure is a planning target, not a delivery forecast, and the sources said shortages of high-bandwidth memory \(HBM\) could prevent Huawei from meeting it. Huawei has asked some customers to supply their own HBM and warned that some products may use older HBM2, HBM2E or LPDDR5 memory instead.

telegram · zaihuapd · Dec 18, 10:37

**「Background」** HBM is high-speed memory used alongside AI chips. Huawei rotating chairman Eric Xu previously said shipments of the company’s Ascend chips had exceeded 1 million in 2026.

**Tags**: `#华为`, `#AI 芯片`, `#HBM`, `#供应链`

---

<a id="item-tech-news-10"></a>
### [Nvidia Reportedly Asks Cloud Providers to Vet Downstream Chip Users](https://thenextweb.com/news/nvidia-neoclouds-export-controls-vet-downstream-customers-cnbc) ⭐️ 7.0/10

Nvidia is reportedly asking cloud companies that rent its chips to vet compute users beyond their direct customers, report suspected export-control violations, and provide vetting records on request. The documents were provided after a U.S. rule restricting Chinese companies’ remote access to advanced AI chips took effect on November 19. In December 3 Senate testimony, Nvidia CEO Jensen Huang said it was nearly impossible for chipmakers to know who uses chips several layers downstream.

telegram · zaihuapd · Dec 18, 14:24

**「Background」** Horizon’s November 17 digest reported that the U.S. Commerce Department had extended export controls on advanced AI chips and servers to remote access, aiming to prevent companies from bypassing restrictions through data centers in third countries. The report did not specify how the remote-access controls would be implemented.

<details><summary>References</summary>
<ul>
<li><a href="https://www.reuters.com/legal/litigation/us-issues-rule-protect-advanced-ai-chips-being-accessed-remotely-2026-11-16/">2026-11-17 — US Extends Advanced AI Chip Controls to Remote Access</a></li>

</ul>
</details>

**Tags**: `#Nvidia`, `#export controls`, `#AI chips`, `#cloud computing`

---