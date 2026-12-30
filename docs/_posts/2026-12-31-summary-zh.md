---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 從 38 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Ladybird 瀏覽器現已支援 Windows](#item-tech-news-1) ⭐️ 7.0/10
2. [glibc 傳出潛伏 26 年的本機提權漏洞](#item-tech-news-2) ⭐️ 7.0/10
3. [終端機指紋辨識：逃逸序列洩露了什麼？](#item-tech-news-3) ⭐️ 7.0/10
4. [阿里推出 Qwen-Audio-4 語音模型系列](#item-tech-news-4) ⭐️ 7.0/10
5. [加州將賦予消費者要求真人客服的權利](#item-tech-news-5) ⭐️ 7.0/10
6. [甲骨文傳向博通融資購買 OpenAI 晶片](#item-tech-news-6) ⭐️ 7.0/10
7. [SpaceX 傳使用 Anthropic 模型訓練 Grok 後遭限制存取](#item-tech-news-7) ⭐️ 7.0/10
8. [Qwen 推出 Image 3.5 影象生成與編輯模型](#item-tech-news-8) ⭐️ 7.0/10
9. [論文提出快速、形式驗證的 Wasm 編譯器](#item-tech-news-9) ⭐️ 7.0/10
10. [小米發布 Xiaomi-Robotics-2，稱機器人連續作業 20 小時](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Ladybird 瀏覽器現已支援 Windows](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

採用獨立瀏覽器引擎的 Ladybird 現已在 Windows 上提供下載，讓 Windows 使用者也能試用。現有資料未說明此次版本的系統需求或功能限制。

hackernews · frabjoused · 12月30日 16:50 · [社群討論](https://news.ycombinator.com/item?id=51120999)

**「背景」** Ladybird 官方表示，Windows alpha 版從 2026.53.0 版開始提供下載。Horizon 11 月 24 日的日報曾報導，Ladybird 首個 alpha 版可在 macOS 和 Linux 上安裝；當時專案提醒，部分網站可能無法運作，瀏覽器也可能當機。

**「社群討論」** 一位留言者表示，他已將 Ladybird 用作終端機圖形框架的網頁內容渲染後端，並看好它的嵌入用途。另一位使用者則回報，在 macOS 上測試時，部分高強度 Canvas 網站和 WebAssembly 音樂工具比 Chrome 慢。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://ladybird.org/posts/windows-alpha/">Ladybird is now available for Windows - Ladybird</a></li>
<li><a href="https://ladybird.org/posts/alpha/">2026-11-24 — Ladybird releases first browser alpha</a></li>

</ul>
</details>

**標籤**: `#Ladybird`, `#Windows`, `#Browser Engines`, `#Web Rendering`

---

<a id="item-tech-news-2"></a>
### [glibc 傳出潛伏 26 年的本機提權漏洞](https://x.com/sysxplore/status/2138055330793693479) ⭐️ 7.0/10

訊息稱，glibc 存在與 UTF-7 錯誤訊息處理有關的本機提權漏洞，可能讓一般使用者取得 root 許可權。轉述指出，Wakefield 的 AI 智慧代理在測試德語錯誤訊息時發現問題，並在 Ubuntu、Debian 和 Fedora 上取得 root；漏洞據稱已於 12 月 8 日修復。原始轉述未列出受影響版本或修復公告，將利用方式簡述為「只改語言設定」也不足以說明完整條件。

telegram · zaihuapd · 12月30日 05:37

**「背景」** glibc 是許多 Linux 發行版使用的 GNU C 函式庫。Wakefield 將此本機提權漏洞列為 CVE-2026-136270，並指出問題涉及翻譯後的錯誤訊息被用作格式化字串。

**「影響」** 報導指出，Ubuntu 和 Debian 已提供修復；管理者應確認所用發行版的 glibc 套件是否已更新至修復版本。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE -2026-136270 · Wakefield</a></li>
<li><a href="https://thehackernews.com/2026/12/26-year-old-glibc-flaw-could-let-local.html">26-Year-Old glibc Flaw Could Let Local Attackers Escalate ...</a></li>
<li><a href="https://linuxsecurity.com/features/glibc-vulnerability-ubuntu-debian-privilege-escalation">glibc Privilege Escalation: Ubuntu and Debian Fixes Explained</a></li>

</ul>
</details>

**標籤**: `#Linux`, `#glibc`, `#本地提權`, `#漏洞修復`

---

<a id="item-tech-news-3"></a>
### [終端機指紋辨識：逃逸序列洩露了什麼？](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 7.0/10

這場影片演講探討精心設計的逃逸序列，可能從終端機模擬器取得哪些資訊，以辨識使用者的終端環境。提供的資料未包含演講內容，因此無法確認演示的實際結果。

hackernews · ryan-c · 12月30日 13:37 · [社群討論](https://news.ycombinator.com/item?id=51118740)

**「背景」** 終端機逃逸序列過去曾涉及安全問題，例如透過視窗標題回報進行命令注入。演講介紹指出，這次的焦點從程式碼執行轉向資訊洩漏。

**「社群討論」** 評論者 jquast 表示，即使終端機沒有自行表明身分，也可能透過不同的 Unicode 字元寬度測量結果辨識；他並稱遊標位置回報的自動回應延遲也是有效訊號。另一位評論者提到演講中的客戶端洩漏示範，並詢問指紋辨識程式碼是否會公開。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color/playlist">Playlist for &quot;40C3: Model Citizens&quot; - media.ccc.de</a></li>

</ul>
</details>

**標籤**: `#terminal emulators`, `#fingerprinting`, `#privacy`, `#escape sequences`

---

<a id="item-tech-news-4"></a>
### [阿里推出 Qwen-Audio-4 語音模型系列](https://www.ithome.com/1/049/656.htm) ⭐️ 7.0/10

阿里巴巴於 12 月 30 日發布 Qwen-Audio-4 系列，涵蓋即時互動（Live）、語音合成（TTS）和語音辨識（ASR），三款模型均已透過千問 AI 平臺提供 API；Live 費用每分鐘最低為人民幣 0.18 元。報導稱，TTS 支援 138 種語言和 24 種方言，在 Artificial Analysis 的語音合成與聲音複製榜單皆名列第一，中文錯誤率為 2.16%，但未提供測試細節。部分模型後訓練使用阿里自研的平頭哥真武 810 晶片。

telegram · zaihuapd · 12月30日 07:04

**「背景」** TTS 將文字轉換為語音，ASR 則將語音轉換為文字。先前一篇 12 月 1 日的報導指出，Qwen-Audio-3.1-TTS-Plus 也曾在 Artificial Analysis 的兩項文字轉語音榜單名列第一。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.openlux.ai/ai-news/378">Qwen - Audio -3.1- TTS -Plus: No. 1 Twice, by 4 and 19 Elo | OpenLux</a></li>

</ul>
</details>

**標籤**: `#Qwen`, `#speech synthesis`, `#speech recognition`, `#multimodal AI`, `#AI APIs`

---

<a id="item-tech-news-5"></a>
### [加州將賦予消費者要求真人客服的權利](https://www.washingtonpost.com/nation/2026/12/30/california-is-giving-customers-right-speak-human/) ⭐️ 7.0/10

據報導，加州消費者很快將有權要求與真人客服交談。現有報導資料未提供規定的完整適用範圍或例外條件。

hackernews · cainxinth · 12月30日 14:15 · [社群討論](https://news.ycombinator.com/item?id=51119124)

**「背景」** 根據其他報導，加州新法將於 2027 年 1 月 1 日生效，要求部分大型企業提供簡單的方式讓消費者請求真人協助。企業也必須善意努力符合規定的回應與等候時間標準。

**「社群討論」** 有網友認為，真人客服若只能照稿回答、無權解決問題，未必比聊天機器人有用。也有網友主張法律應要求客服達到良好結果，而非指定必須由真人提供服務。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.hunton.com/hunton-retail-law-resource/californias-new-chatbot-law-requires-human-customer-service-access">California’s New Chatbot Law Requires Human Customer-Service ...</a></li>
<li><a href="https://www.usatoday.com/story/news/nation/california/2026/12/09/new-california-law-limits-ai-customer-service-hurdles/93165356007/">New California law limits AI customer service hurdles</a></li>

</ul>
</details>

**標籤**: `#California regulation`, `#customer support`, `#AI chatbots`, `#technology policy`

---

<a id="item-tech-news-6"></a>
### [甲骨文傳向博通融資購買 OpenAI 晶片](https://www.cnbc.com/2026/12/30/oracle-broadcom-financing-openai-chips.html) ⭐️ 7.0/10

《The Information》引述兩名知情人士報導，甲骨文已安排向博通借款最多 157 億美元，購買 OpenAI 的 Jalapeño 晶片，並可能將晶片租給 OpenAI。甲骨文與博通的監管檔案披露了相符的條款，但未點名交易物件或晶片。

telegram · zaihuapd · 12月30日 07:31

**「背景」** Horizon 12 月 17 日的日報曾引述 SemiAnalysis 指出，Jalapeño 是 OpenAI 首款自研晶片，並已接受 AgentX 測試。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://x.com/SemiAnalysis_/status/2132922319513239687">2026-12-17 — OpenAI Jalapeño Shows 17.1× Nvidia Efficiency in One Test</a></li>

</ul>
</details>

**標籤**: `#AI晶片`, `#甲骨文`, `#博通`, `#OpenAI`, `#基礎設施融資`

---

<a id="item-tech-news-7"></a>
### [SpaceX 傳使用 Anthropic 模型訓練 Grok 後遭限制存取](https://www.nytimes.com/2026/12/30/technology/ai-elon-musk-spacex-anthropic-openai.html) ⭐️ 7.0/10

《紐約時報》報導，SpaceX 工程師曾私下使用 Anthropic 模型訓練 Grok，Anthropic 高層投訴後，相關存取遭到限制。據報導，11 月 SpaceX 與特斯拉工程師一度被停用 Anthropic 模型；SpaceX 數百名參與 Grok 訓練的資料標註人員也被要求停用外部 AI 模型，相關專案隨後關閉。特斯拉員工和部分 SpaceX 工程師幾天後恢復存取，但參與 Grok 訓練的人員被永久切斷存取，Anthropic 也取得稽核權。

hackernews · mraniki · 12月30日 18:09 · [社群討論](https://news.ycombinator.com/item?id=51121955)

**「背景」** 模型蒸餾是利用既有模型產生的資料訓練另一個模型；供應資料未明確交代本案的具體訓練方法。Horizon 12 月 21 日的日報曾報導，Anthropic 據傳計畫限制使用 Claude 協助預訓練新模型，但當時無法確認限制的時間、範圍及實施方式。

**「社群討論」** 一名留言者認為，報導雖然介紹了模型蒸餾，卻沒有直接說明 SpaceX 是否使用該方法，因此質疑事件細節是否清楚。另有留言者主張，模型輸出的權利歸屬使其用於訓練並無不妥；這是留言者的立場，並非已確立的法律結論。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html">2026-12-21 — Anthropic Reportedly Plans Claude Pretraining Restrictions</a></li>

</ul>
</details>

**標籤**: `#Grok`, `#Anthropic`, `#AI model training`, `#SpaceX`

---

<a id="item-tech-news-8"></a>
### [Qwen 推出 Image 3.5 影象生成與編輯模型](https://x.com/Alibaba_Qwen/status/2138184689110405281) ⭐️ 7.0/10

Qwen 推出 Qwen-Image-3.5，支援文字生圖、圖生圖及多輪編輯。官方表示，模型可參考最多 10 張圖片、原生輸出 RGBA 透明影象並渲染數十種語言，且經過 100 輪以上編輯仍能維持畫素級一致性；這些表現尚無獨立測試佐證。價格方面，輸入圖片每張 0.008 美元，1K 和 2K 同價；輸出圖片每張 1K 為 0.012 美元、2K 為 0.024 美元。

telegram · zaihuapd · 12月30日 09:56

**「背景」** Horizon 9 月 21 日的日報曾報導，Qwen Image 2.1 是一款 7B 開放權重文字生圖模型，已支援原生透明影象輸出。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://qwen.ai/blog?id=qwen-image-2.1">2026-09-21 — Qwen Image 2.1</a></li>

</ul>
</details>

**標籤**: `#Qwen`, `#image generation`, `#image editing`, `#multimodal AI`

---

<a id="item-tech-news-9"></a>
### [論文提出快速、形式驗證的 Wasm 編譯器](https://arxiv.org/abs/2612.42643) ⭐️ 7.0/10

一篇論文提出了快速、經形式驗證的 WebAssembly（Wasm）編譯器，目標是提供更可信的編譯方式。現有資料未提供具體效能資料，因此無法判斷其速度表現。

hackernews · matt\_d · 12月30日 07:55 · [社群討論](https://news.ycombinator.com/item?id=51115843)

**「背景」** 形式驗證使用數學證明檢查系統是否符合指定性質，但證明仍依賴其模型與前提。論文摘要的外部整理指出，這個編譯器將 Wasm 轉換為 C，並證明語意正確性與沙箱隔離性。

**「社群討論」** 一位留言者引用 W2F 與 WasmCert 對資料區段處理不同的例子，擔心無法滿足的證明前提可能讓定理變成空真。另有留言者表示，該編譯器只支援 Wasm 1.0，且目前似乎找不到原始碼；這些說法尚未獲得獨立確認。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.emergentmind.com/papers/2612.42643">A fast, formally verified, and trustworthy Wasm compiler</a></li>

</ul>
</details>

**標籤**: `#WebAssembly`, `#formal verification`, `#compilers`, `#trusted computing`

---

<a id="item-tech-news-10"></a>
### [小米發布 Xiaomi-Robotics-2，稱機器人連續作業 20 小時](https://t.cj.sina.com.cn/articles/view/5953466493/162dab07d06101j00g) ⭐️ 7.0/10

小米發布具身模型 Xiaomi-Robotics-2，稱其在 48 項開放任務評測中，平均任務進度為 78.1%，成功率為 54.2%。小米表示，在小米汽車工廠拆料箱工位，該模型驅動兩臺機器人連續自主作業 20 小時，折疊了 3,294 個料箱。小米另稱，新模型只需五分之一的微調資料，就能達到上一代使用全部資料的表現，並計畫開源模型及提供 API 服務。這些效能資料尚缺獨立驗證，開源與 API 也仍屬計畫。

telegram · zaihuapd · 12月30日 11:40

**「背景」** Horizon 12 月 3 日的日報曾報導，小米推出用於多視角生成與編輯的 Xiaomi-Robotics-U1，並稱其產生的編輯資料可提升上一代 Xiaomi-Robotics-1 在未見環境中的任務成功率；當時的結果也缺少獨立驗證。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://card.weibo.com/article/m/show/id/2309405371737000247323">2026-12-03 — 小米發布多視角生成與編輯模型 Xiaomi-Robotics-U1</a></li>

</ul>
</details>

**標籤**: `#具身智慧`, `#機器人`, `#工業自動化`, `#小米`

---
{% endraw %}
