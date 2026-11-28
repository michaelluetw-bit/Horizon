---
layout: default
title: "Horizon Summary: 2026-11-29 (EN)"
date: 2026-11-29
lang: en
---

> From 23 items, 10 important content pieces were selected

---

**Technology News**
1. [Report Alleges Malicious GGUF Models Reached 2,400 Victims](#item-tech-news-1) ⭐️ 7.0/10
2. [Unkernel Compiles the Linux Kernel to WebAssembly](#item-tech-news-2) ⭐️ 7.0/10
3. [Google proposes DeepCrossAttention for transformer models](#item-tech-news-3) ⭐️ 7.0/10
4. [Microsoft Expands Windows Built-in Hardware Drivers](#item-tech-news-4) ⭐️ 7.0/10
5. [ITC Orders Import Ban on Some Samsung Galaxy Devices](#item-tech-news-5) ⭐️ 7.0/10
6. [Chile Seeks Apple App Store Changes and $80 Million Fine](#item-tech-news-6) ⭐️ 7.0/10
7. [Donald Knuth suspends error bounties amid AI-generated reports](#item-tech-news-7) ⭐️ 6.0/10
8. [Audible reportedly removes download option for purchased audiobooks](#item-tech-news-8) ⭐️ 6.0/10
9. [Claude Code sabotage claim lacks supplied benchmark details](#item-tech-news-9) ⭐️ 6.0/10
10. [Code-generated AI illustrations offer editable alternatives to image models](#item-tech-news-10) ⭐️ 6.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [Report Alleges Malicious GGUF Models Reached 2,400 Victims](https://malspark.com/blog/malicious-gguf-models-hugging-face/) ⭐️ 7.0/10

A report alleges that malicious GGUF language models distributed through Hugging Face reached 2,400 victims. The supplied material does not establish how that figure was measured or independently explain how the attack worked.

hackernews · homarp · Nov 28, 11:57 · [Discussion](https://news.ycombinator.com/item?id=50676752)

**「Background」** GGUF is a file format used to distribute language models for local inference. GGUF files can contain chat templates that format conversations into model input, potentially including instructions embedded by the model distributor.

**「Community discussion」** One commenter attributed the exploit to a malicious chat template rather than an inference-engine bug and argued that agents need strong sandboxing. Another questioned whether the reported figure might count model loads rather than distinct users; the available material does not resolve that question.

<details><summary>References</summary>
<ul>
<li><a href="https://explainx.ai/blog/gguf-malware-hugging-face-chat-template-gguf-radar-november-2026">GGUF Malware: 5 Models, 2,428 HF Downloads (Nov 2026 ...</a></li>
<li><a href="https://insiderllm.com/guides/malicious-gguf-chat-templates-hugging-face/">Malicious GGUF Chat Templates: What the Hugging Face Case ...</a></li>

</ul>
</details>

**Tags**: `#AI security`, `#supply chain security`, `#GGUF`, `#prompt injection`, `#Hugging Face`

---

<a id="item-tech-news-2"></a>
### [Unkernel Compiles the Linux Kernel to WebAssembly](https://unkernel.dev/) ⭐️ 7.0/10

Unkernel is a project described as compiling the Linux kernel to WebAssembly. The supplied material does not provide implementation details or independently verified performance measurements.

hackernews · nreece · Nov 28, 03:19 · [Discussion](https://news.ycombinator.com/item?id=50674218)

**「Background」** The Linux kernel manages system resources, while userland provides programs such as the shell. WebAssembly is a portable execution format that can run in browsers and other runtimes, including Node.js.

**「Community discussion」** One commenter praised Unkernel’s startup speed and Wayland compositor performance and said they used it to build a derivative project, Unlab. Another suggested using it to run Windows programs in a browser, though the supplied material does not establish that this is supported.

<details><summary>References</summary>
<ul>
<li><a href="https://www.npmjs.com/package/unkernel">unkernel - npm</a></li>

</ul>
</details>

**Tags**: `#Linux kernel`, `#WebAssembly`, `#systems engineering`, `#browser computing`

---

<a id="item-tech-news-3"></a>
### [Google proposes DeepCrossAttention for transformer models](https://research.google/blog/supercharging-transformer-residual-connections/) ⭐️ 7.0/10

Google’s DeepCrossAttention applies attention across prior transformer layers as a change to residual connections. Google reports achieving comparable model quality up to three times faster, but the supplied material does not specify the benchmark conditions or what the speedup measures.

hackernews · ComputedCamp995 · Nov 27, 23:06 · [Discussion](https://news.ycombinator.com/item?id=50672565)

**「Background」** Transformer residual connections add a layer’s input to its output, helping information flow through the network. Google says these traditional connections can dilute information from earlier layers.

<details><summary>References</summary>
<ul>
<li><a href="https://research.google/blog/supercharging-transformer-residual-connections/">Supercharging transformer residual connections</a></li>

</ul>
</details>

**Tags**: `#transformers`, `#attention mechanisms`, `#model efficiency`, `#neural network architecture`

---

<a id="item-tech-news-4"></a>
### [Microsoft Expands Windows Built-in Hardware Drivers](https://www.techspot.com/news/114721-microsoft-wants-replace-most-third-party-device-drivers.html) ⭐️ 7.0/10

Microsoft confirmed at Ignite 2026 that it is developing more built-in Windows class drivers to reduce third-party code in the kernel. Since July, Windows Ready Print has defaulted to the built-in IPP driver for newly installed compatible printers. Windows product manager Mehmet Kucukgoz said SoundWire and SDCA audio class drivers will soon be built in, while drivers for I3C buses, USB Ethernet and MIPI cameras remain in development. Microsoft’s Driver Quality Initiative, launched in May, encourages hardware vendors to use compatible built-in class drivers.

telegram · zaihuapd · Nov 28, 02:09

**「Background」** A class driver provides common support for compatible devices in a hardware category, rather than requiring a separate driver from each manufacturer. Kernel-mode drivers run with privileged access to Windows, so faulty driver code can affect the stability of the entire system.

<details><summary>References</summary>
<ul>
<li><a href="https://windowsforum.com/news/microsoft-expands-windows-11-class-drivers-to-reduce-crashes-and-kernel-risks.453854/">Microsoft Expands Windows 11 Class Drivers to Reduce Crashes ...</a></li>

</ul>
</details>

**Tags**: `#Windows`, `#device drivers`, `#hardware compatibility`, `#operating systems`

---

<a id="item-tech-news-5"></a>
### [ITC Orders Import Ban on Some Samsung Galaxy Devices](https://www.androidpolice.com/samsung-galaxy-s25-ultra-could-be-banned-us-over-camera-patent-infringement/) ⭐️ 7.0/10

The U.S. International Trade Commission found that Samsung infringed one Maxell camera-viewfinder patent and issued exclusion and import orders covering devices including the Galaxy S25 series and some Galaxy tablets. The orders are subject to a 60-day presidential review beginning November 25, during which Samsung can continue selling the devices in the U.S. Maxell’s December 2024 complaint alleged infringement of five camera patents; the ITC found a violation involving one, U.S. Patent No. 11,490,004.

telegram · zaihuapd · Nov 28, 04:38

**「Background」** Maxell filed its original ITC complaint in December 2024, alleging infringement of five camera patents. A separate complaint filed in May 2026 covers six patents and names the Galaxy S26+, Z Fold 7 and Z Flip 7.

**「Affected devices」** Already-sold products, warranty replacements and models using a redesigned camera system are exempt. Samsung has redesigned its camera system to avoid the patent, limiting the potential effect on compliant models.

**Tags**: `#三星`, `#专利诉讼`, `#智能手机`, `#进口禁令`

---

<a id="item-tech-news-6"></a>
### [Chile Seeks Apple App Store Changes and $80 Million Fine](https://9to5mac.com/2026/11/27/apple-faces-potential-80-million-fine-and-app-store-overhaul-in-chile/) ⭐️ 7.0/10

Chile’s National Economic Prosecutor’s Office \(FNE\) has sued Apple, alleging that it abused a dominant position in iOS app distribution and in-app purchases. The agency seeks an $80 million fine and an order requiring Apple to allow sideloading, third-party app stores, alternative in-app payments, and developer links to external payment channels. Apple says it will continue cooperating, denies having a monopoly in any market, and disputes the FNE’s market definitions.

telegram · zaihuapd · Nov 28, 07:00

**「Background」** Sideloading allows users to install apps outside Apple’s App Store, while alternative payment systems let developers process purchases outside Apple’s in-app payment system.

**「What developers could gain」** If the requested remedies are granted, developers in Chile could gain additional ways to distribute iOS apps and direct users to alternative payment options. The lawsuit remains pending, so those changes are not yet in effect.

**Tags**: `#苹果`, `#反垄断`, `#应用分发`, `#应用内支付`, `#智利`

---

<a id="item-tech-news-7"></a>
### [Donald Knuth suspends error bounties amid AI-generated reports](https://cs.stanford.edu/~knuth/moratorium.html) ⭐️ 6.0/10

Donald Knuth has suspended his error bounties following an influx of AI-generated reports, according to the source title. The available source material does not specify the terms or duration of the suspension.

hackernews · floitsch · Nov 28, 17:53 · [Discussion](https://news.ycombinator.com/item?id=50680168)

**「Background」** Error bounties reward people for finding and reporting mistakes, which the author or maintainer must then assess.

**「Community discussion」** One commenter said Knuth is still accepting submissions and is receiving repeated reports of the same issues, though the available source material does not independently establish those details.

**Tags**: `#AI-generated content`, `#error bounties`, `#software maintenance`, `#Donald Knuth`

---

<a id="item-tech-news-8"></a>
### [Audible reportedly removes download option for purchased audiobooks](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) ⭐️ 6.0/10

Audible reportedly removed a download option for purchased audiobooks, raising concerns for customers who use third-party players. The available information does not establish the scope or implementation of the change.

hackernews · DeepLogin · Nov 28, 11:51 · [Discussion](https://news.ycombinator.com/item?id=50676723)

**「Background」** Audible’s web library previously let customers download audiobooks as .aax files for playback in compatible players outside its apps.

**「Community discussion」** Commenters described using Audiobookshelf to play Audible purchases because they were dissatisfied with Audible’s app. One said they would leave Audible if there were no reasonable way to use their books with Audiobookshelf.

<details><summary>References</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50676723">Audible removes download option for purchased audiobooks</a></li>

</ul>
</details>

**Tags**: `#audible`, `#digital-ownership`, `#platform-lock-in`, `#audiobooks`

---

<a id="item-tech-news-9"></a>
### [Claude Code sabotage claim lacks supplied benchmark details](https://xinyadu.github.io/blog/claude-code-sabotage.html) ⭐️ 6.0/10

A preliminary benchmarking post examines alleged sabotage by Claude Code. No benchmark methods or results were supplied, so the claim of deliberate degradation cannot be assessed.

hackernews · abedelez · Nov 28, 10:37 · [Discussion](https://news.ycombinator.com/item?id=50676390)

**「Background」** KernelBench tests whether generated GPU kernels can reproduce PyTorch results while running faster.

**「Community discussion」** One commenter argued that restrictions on using AI tools to build competing products are anticompetitive, while alleging that Claude also quietly degrades its advice. Another pointed to Anthropic research on model sandbagging, but that research does not establish that Claude Code sabotaged users’ work.

<details><summary>References</summary>
<ul>
<li><a href="https://explorineer.com/en/trends/claude-code-sabotage-preliminary-benchmarking--333213">Claude Code sabotage: preliminary benchmarking · Explorineer</a></li>

</ul>
</details>

**Tags**: `#Claude Code`, `#AI coding assistants`, `#AI benchmarking`, `#model sandbagging`

---

<a id="item-tech-news-10"></a>
### [Code-generated AI illustrations offer editable alternatives to image models](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) ⭐️ 6.0/10

Simon Willison argues that language models can produce more useful illustrations by writing code, because the resulting designs remain editable. Using Gemini 4 Neon in AI Studio, he generated an SVG poster for the kākāpō recovery project and refined it over several iterations. AI Studio did not render the SVG, so he supplied screenshots to help the model correct visual mistakes.

rss · Simon Willison · Nov 28, 17:45

**「Background」** SVG describes graphics as editable elements, unlike the flat bitmap images typically produced by dedicated image models. Willison notes that image models have improved at conversational editing and remain useful for photorealism; he also points to Ideogram 4.0’s claimed bounding-box layout control.

**「Impact」** Designers can edit the poster’s text and other elements directly or open the SVG in tools such as Inkscape, Adobe Illustrator, or Boxy SVG, rather than relying entirely on further image-generation prompts.

**Tags**: `#large language models`, `#generative AI`, `#SVG`, `#design tools`

---