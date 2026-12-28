---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 34 items, 10 important content pieces were selected

---

**Technology News**
1. [OpenSSH 10.7 reports security fixes and cryptography changes](#item-tech-news-1) ⭐️ 8.0/10
2. [China’s First AI Law Draft Enters Initial Legislative Review](#item-tech-news-2) ⭐️ 8.0/10
3. [FastAPI adds MCP support through FastMCP](#item-tech-news-3) ⭐️ 8.0/10
4. [Cacti flaw allows administrator creation under certain nginx configurations](#item-tech-news-4) ⭐️ 8.0/10
5. [Ansible Galaxy registry reportedly compromised](#item-tech-news-5) ⭐️ 8.0/10
6. [Trump Will Let Chip Export Control Bill Become Law Without Signing](#item-tech-news-6) ⭐️ 7.0/10
7. [Starlink terminal hacking presented at Chaos Communication Congress](#item-tech-news-7) ⭐️ 7.0/10
8. [Japan Eases Equipment Rules for Driverless Vehicles](#item-tech-news-8) ⭐️ 7.0/10
9. [Claude Desktop device-check test reportedly shut down](#item-tech-news-9) ⭐️ 7.0/10
10. [Trojan Targets Windows AI Development Environments](#item-tech-news-10) ⭐️ 7.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 reports security fixes and cryptography changes](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 includes numerous bug fixes, some with security impact, according to the release notes quoted by the submitter. The project also describes the release as its initial response to concerns about classical cryptography, particularly finite-field cryptography and elliptic-curve cryptography over 256-bit prime fields. The supplied excerpt does not identify the vulnerabilities or specify the cryptographic changes.

hackernews · hellcow · Dec 28, 13:41 · [Discussion](https://news.ycombinator.com/item?id=51087429)

**「Background」** Horizon’s December 6 digest reported an OpenSSH commit changing the default type for newly generated keys to ECDSA NIST P-384. That report did not establish which release would include the change, and the supplied excerpt does not confirm whether it is in 10.7.

**「Community discussion」** One commenter cautioned that distribution updates can take months and suggested that some changes might require upgrades at both ends of a connection. Another asked about a smaller, maintained alternative to OpenSSH with fewer backward-compatibility features.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8">2026-12-06 — OpenSSH Changes Default Generated Key Type to ECDSA P-384</a></li>

</ul>
</details>

**Tags**: `#OpenSSH`, `#security updates`, `#cryptography`, `#open source`

---

<a id="item-tech-news-2"></a>
### [China’s First AI Law Draft Enters Initial Legislative Review](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

China’s draft artificial intelligence law was submitted for its first review by the National People’s Congress Standing Committee on December 28. The six-chapter, 81-article draft covers AI development, governance and international cooperation. It calls for lifecycle-wide safety risk prevention and tiered, classified governance, and specifies legal liability for failures to fulfill safety obligations that lead to risks or serious consequences.

telegram · zaihuapd · Dec 28, 08:18

**「Legislative status」** The proposal is a draft under initial review, not an enacted law. The source does not specify when it might take effect.

**Tags**: `#人工智能`, `#中国立法`, `#人工智能治理`, `#安全监管`

---

<a id="item-tech-news-3"></a>
### [FastAPI adds MCP support through FastMCP](https://fastapi.tiangolo.com/tutorial/mcp/) ⭐️ 8.0/10

FastAPI now supports the Model Context Protocol \(MCP\) through FastMCP. A developer who examined the integration says it packages FastMCP as a dependency rather than replacing it.

hackernews · tiangolo · Dec 28, 12:43 · [Discussion](https://news.ycombinator.com/item?id=51086720)

**「Background」** MCP is a client-server protocol that can give AI agents access to tools and APIs. FastAPI’s documentation warns that its dependencies, including authentication dependencies, do not automatically apply to MCP tools; by default, anyone who can reach the MCP server can call its tools.

**「Impact」** Developers exposing MCP tools should protect them separately and check whether dependency-only parameters are exposed as client-supplied arguments.

**「Community discussion」** One commenter welcomed the integration but argued that agents should use short-lived, tightly scoped credentials rather than long-lived tokens to limit potential damage.

<details><summary>References</summary>
<ul>
<li><a href="https://fastapi.tiangolo.com/tutorial/mcp/">MCP - Model Context Protocol - FastAPI</a></li>

</ul>
</details>

**Tags**: `#FastAPI`, `#MCP`, `#AI agents`, `#API security`

---

<a id="item-tech-news-4"></a>
### [Cacti flaw allows administrator creation under certain nginx configurations](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti versions 1.2.0 through 1.2.31 have a critical vulnerability that can let unauthenticated attackers create permanent administrator accounts when nginx forwards requests to PHP-FPM without first checking whether the requested file exists. The issue has a severity score of 9.8 and is tracked as GHSA-qpc4-4j9q-wc9g; no CVE or patch has been reported. Proof-of-concept code is public, but no attacks have been confirmed.

telegram · zaihuapd · Dec 28, 13:57

**「Background」** Cacti is a network monitoring tool. In affected deployments, nginx forwards PHP requests to PHP-FPM for processing.

**「What operators can do」** Operators should restrict access, add file-existence checks to PHP locations in nginx or set cgi.fix\_pathinfo=0. They should also review accounts and SNMP strings.

**Tags**: `#Cacti`, `#security vulnerability`, `#nginx`, `#PHP-FPM`

---

<a id="item-tech-news-5"></a>
### [Ansible Galaxy registry reportedly compromised](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

A report claims that Ansible Galaxy, the official registry for Ansible collections, was compromised. The available material does not establish which collections, if any, were modified or distributed maliciously.

hackernews · geerlingguy · Dec 28, 17:00 · [Discussion](https://news.ycombinator.com/item?id=51090466)

**「Background」** Ansible Galaxy distributes collections used with Ansible automation. Lava says it discovered the compromise on December 26, 2026, and attributes it to a zero-day vulnerability affecting the registry’s production infrastructure.

**「What users can do」** A community commenter advised organizations to verify the integrity of collections downloaded since December 7, including those obtained through mirrors or caches. The commenter also linked to a forum post about checking installed collections, versions, paths, sources, and dates.

<details><summary>References</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**Tags**: `#Ansible`, `#supply chain security`, `#package registries`, `#open source`

---

<a id="item-tech-news-6"></a>
### [Trump Will Let Chip Export Control Bill Become Law Without Signing](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

President Donald Trump says he will neither sign nor veto the 2026 export control bill, allowing it to become law on January 1, 2027. He called the measure unnecessary and harmful to U.S. national security and relations with China. The supplied account says the bill restricts exports of advanced AI chips, including Nvidia Blackwell-class products, and calls for licensing rules covering remote access to controlled chips; the effective dates of individual provisions remain unclear.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** U.S. chip exports to China were already subject to Commerce Department restrictions under a broader export-control framework that includes the Export Control Reform Act of 2018. The new bill would place specific chip-performance thresholds in federal law, according to the supplied account.

**「Impact」** According to the supplied account, chipmakers would face additional licensing scrutiny, including a requirement for the Commerce Department to provide Congress with proposed export licenses 15 days before approval. The account also describes a cap on shipments of controlled chips to China and Macau relative to U.S. deliveries of the same model.

<details><summary>References</summary>
<ul>
<li><a href="https://www.everycrsreport.com/reports/R48642.html">U.S. Export Controls and China : Advanced... - EveryCRSReport.com</a></li>

</ul>
</details>

**Tags**: `#芯片出口管制`, `#人工智能芯片`, `#半导体产业`, `#美中科技政策`

---

<a id="item-tech-news-7"></a>
### [Starlink terminal hacking presented at Chaos Communication Congress](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

A Chaos Communication Congress talk examines how researchers hacked a Starlink user terminal. The supplied material does not identify affected terminal models or software versions.

hackernews · ersinesen · Dec 28, 13:07 · [Discussion](https://news.ycombinator.com/item?id=51086990)

**「Background」** In the talk description, the researchers say their full-chain exploit required only access to the terminal’s local network, unlike earlier attacks that required invasive physical access.

**「Discussion」** Two commenters report that SpaceX fixed a TFTP daemon issue on the same day it was disclosed; one points to the talk’s recording as the source. Another commenter also claims SpaceX paid a $100,000 reward, but the supplied material does not independently verify that claim.

<details><summary>References</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal</a></li>

</ul>
</details>

**Tags**: `#Starlink`, `#embedded security`, `#vulnerability disclosure`, `#network security`

---

<a id="item-tech-news-8"></a>
### [Japan Eases Equipment Rules for Driverless Vehicles](https://claypier.com/mlit-driverless-vehicle-safety-standards) ⭐️ 7.0/10

Japan’s transport ministry reportedly revised vehicle safety standards effective December 27, 2026, exempting automated vehicles without a driver’s seat from requirements for equipment including steering wheels, pedals and mirrors. The exemption applies only to vehicles whose speed when driven manually does not exceed 6 km/h. An exemption from occupant crash-protection standards applies only to driverless-seat trucks; passenger cars and buses must still comply. The revision also introduces UN Level 3 and Level 4 automation standards, including a safety requirement relative to a competent and careful human driver, for new vehicle models from January 30, 2027, and continuing-production models from September 1, 2028.

telegram · zaihuapd · Dec 28, 02:34

**「Background」** Level 3 automation requires a human driver to take over when requested, while Level 4 can perform the driving task without human intervention within specified operating conditions.

**Tags**: `#自动驾驶`, `#日本`, `#车辆安全`, `#监管政策`

---

<a id="item-tech-news-9"></a>
### [Claude Desktop device-check test reportedly shut down](https://x.com/WildVariable01/status/2137028909870858703) ⭐️ 7.0/10

A report alleges that Claude Desktop’s Umber Finch module ran 153 system queries and produced a 136-field report during an offline Windows test. The reported fields included device identifiers, hardware, proxy and port information, input activity, secure boot and TPM status, and virtual-machine characteristics. The source attributes a statement to Anthropic saying the test targeted some accounts to identify account farms and resellers, did not read chat content, and has been shut down; those claims are not independently verified in the supplied material.

telegram · zaihuapd · Dec 28, 03:28

**「Background」** Device fingerprinting uses characteristics of a device and its environment to help distinguish it from others. The source also alleges that Claude Code has separate collection logic involving account IDs, working directories and Git branches; it does not establish that this was part of the Desktop test.

**「Community discussion」** One Hacker News commenter alleged that the module and its reports were encrypted, making the transmitted data difficult for users to inspect, and criticized the lack of transparency. Another asked whether the module actually logged keystrokes; the supplied material does not establish that it did.

**Tags**: `#Claude Desktop`, `#device fingerprinting`, `#privacy`, `#AI applications`

---

<a id="item-tech-news-10"></a>
### [Trojan Targets Windows AI Development Environments](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

China’s National Computer Virus Emergency Response Center and other agencies say they have found a Trojan targeting Windows AI development environments. They report that it disguises itself as a Windows service, evades detection through delayed sleep and anti-debugging techniques, steals credentials from Claude Code, Cursor IDE, Telegram, Discord and 18 browsers, and uses CPU and GPU resources for cryptocurrency mining. The report says the Trojan can run seven mining programs for more than 30 cryptocurrencies, but does not specify how it spreads or how many systems are affected.

telegram · zaihuapd · Dec 28, 06:00

**「Background」** Windows services are processes that can run in the background without an interactive user session. Malware can impersonate a service to blend in with legitimate system activity.

**「Impact」** Affected developers could lose access to sensitive accounts or information, while unauthorized mining consumes computing resources. Those who suspect an infection should investigate the affected system and secure potentially exposed accounts.

**Tags**: `#网络安全`, `#恶意软件`, `#AI 开发工具`, `#凭据窃取`, `#Windows`

---
{% endraw %}
