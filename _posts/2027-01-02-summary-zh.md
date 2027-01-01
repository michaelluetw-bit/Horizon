---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

{% raw %}
> 從 30 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Anthropic 誤將 Claude 標題與位置資料傳給 Sift](#item-tech-news-1) ⭐️ 8.0/10
2. [Matt Godbolt 推出 CPU 執行視覺化專案 OoOpsie](#item-tech-news-2) ⭐️ 7.0/10
3. [unkernel 將 Linux 核心編譯為 WebAssembly](#item-tech-news-3) ⭐️ 7.0/10
4. [Travis CI 線上平臺傳將於 2027 年 6 月底停止服務](#item-tech-news-4) ⭐️ 7.0/10
5. [Grok 5 開放測試，River 發布開放權重模型](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI 傳第三季營運虧損 135 億美元，擬於 2027 年上半年上市](#item-tech-news-6) ⭐️ 7.0/10
7. [特斯拉首度展示第三代 Optimus 踢足球、搬沙發](#item-tech-news-7) ⭐️ 7.0/10
8. [MinerU 將複雜檔案轉為 Markdown 與 JSON](#item-tech-news-8) ⭐️ 6.0/10
9. [TRELLIS.3 引發 3D 生成與遊戲素材討論](#item-tech-news-9) ⭐️ 6.0/10
10. [軟體瓶頸在需求而非供給？](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Anthropic 誤將 Claude 標題與位置資料傳給 Sift](https://x.com/AnthropicAI/status/2138823726552809906) ⭐️ 8.0/10

Anthropic 承認，曾意外將 Claude 使用者的聊天、專案與 Artifacts 標題傳給反詐欺供應商 Sift，部分情況下還共享了行動裝置位置資料。受影響範圍包括 2024 年 6 月至 2026 年 12 月的 Claude 網頁版、桌面版及 Claude Code 等，Claude API 等入口不受影響；行動版使用者需升級至 1.260709 或更新版本。Anthropic 表示正修復問題並與 Sift 合作刪除資料；Sift 稱不會使用這些標題訓練模型。Anthropic 技術長 Rahul Patil 也就近期兩起隱私事件道歉，並承諾審查供應商合作及資料收集做法。

telegram · zaihuapd · 1月1日 03:23

**「背景」** Sift 是 Anthropic 用來偵測假帳號與詐欺的外部供應商；另據報導，Anthropic 此前數日才從 Claude 桌面應用程式移除一個指紋辨識模組。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider">Chat titles and location data erroneously shared with our fraud...</a></li>
<li><a href="https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html">Anthropic Admits Sharing Claude Chat Titles With Fraud Detection...</a></li>

</ul>
</details>

**標籤**: `#Anthropic`, `#Claude`, `#資料隱私`, `#第三方供應商`

---

<a id="item-tech-news-2"></a>
### [Matt Godbolt 推出 CPU 執行視覺化專案 OoOpsie](https://ooopsie.dev/#program=sum-array) ⭐️ 7.0/10

Matt Godbolt 推出新專案 OoOpsie，似乎用來視覺化 CPU 的指令執行過程。現有資料未完整說明其功能或支援範圍。

hackernews · gidellav · 1月1日 18:32 · [社群討論](https://news.ycombinator.com/item?id=51150192)

**「背景」** 根據外部介紹，OoOpsie 是在瀏覽器中呈現 CPU 亂序執行的模擬器。亂序執行指處理器不必完全按照程式中的順序執行指令。

**「社群討論」** 有讀者認為命令列工具 llvm-mca 可提供類似資訊；另一名讀者則批評介面資訊與動畫過多，增加認知負擔。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://legit.show/s/ooopsie-dev">OoOpsie — OoOpsie is a browser-based simulator that shows how ...</a></li>

</ul>
</details>

**標籤**: `#CPU architecture`, `#performance analysis`, `#developer tools`, `#instruction execution`

---

<a id="item-tech-news-3"></a>
### [unkernel 將 Linux 核心編譯為 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Pooya Parsa 開發的 unkernel 將 Linux 核心編譯為 WebAssembly，由核心直接處理系統呼叫。Simon Willison 表示它可在瀏覽器中運作；另有 unkernel-rs 套件，讓 Rust 和 Python 透過 Wasmtime 執行 Linux 7.x 微型虛擬機器。Willison 認為它比完整電腦模擬更小、更快，但文章未提供效能測試或安全性評估。

rss · Simon Willison · 12月31日 23:47

**「背景」** 相較於模擬整部電腦的 v86，unkernel 直接將核心編譯為 WebAssembly。不過，使用者程式仍透過名為 kwemu 的 AArch64 CPU 模擬器執行。

**「實際應用」** 對 Rust 和 Python 開發者而言，unkernel-rs 提供了透過 Wasmtime 執行 Linux 環境的方式。computerplease 則使用 unkernel 在 Cloudflare Durable Objects 中執行 Linux 機器。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/pithings/unkernel">GitHub - pithings / unkernel : A real Linux kernel , compiled to...</a></li>

</ul>
</details>

**標籤**: `#WebAssembly`, `#Linux`, `#Sandboxing`, `#Open Source`

---

<a id="item-tech-news-4"></a>
### [Travis CI 線上平臺傳將於 2027 年 6 月底停止服務](https://news.ycombinator.com/item?id=51150413) ⭐️ 7.0/10

一名 Travis CI 客戶在 Hacker News 貼出據稱收到的通知，指出 Travis CI 線上 CI/CD 平臺將在 2027 年 6 月 30 日後停止提供服務。通知稱，在此之前服務將照常運作；目前提供的訊息來自客戶轉貼，並非直接提供的公司公告。

hackernews · smsm42 · 1月1日 18:48

**「背景」** CI/CD 平臺協助開發團隊自動化程式碼的建置、測試與交付流程。Travis CI 是提供這類服務的平臺之一。

**「影響」** 依賴 Travis CI 線上平臺的團隊需要在服務停止前規劃遷移，以免建置和測試流程中斷。

**「社群討論」** 多名留言者回憶 Travis CI 曾是他們使用的早期 CI 服務；一名開源維護者特別提到其介面、快取與通知功能曾讓他更願意探索 CI。

**標籤**: `#Travis CI`, `#CI/CD`, `#Developer Tools`, `#Service Shutdown`

---

<a id="item-tech-news-5"></a>
### [Grok 5 開放測試，River 發布開放權重模型](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 7.0/10

SpaceX Super Intelligence 推出需申請加入的 Grok 5 測試版：這個 1.8 兆引數的迴圈 Transformer 模型使用新 C++ 技術堆疊，在 22 萬顆 NVIDIA GPU 上訓練了 11 天。API 測試期間價格五折，標準價為每百萬輸入、輸出及快取 token 分別 2 美元、6 美元及 0.2 美元。同日，River 發布開放權重模型 River-1-Base，具備 2.66 兆總引數、528 億活躍引數及 100 萬 token 上下文。

rss · Simon Willison · 12月31日 23:33

**「背景」** Horizon 9 月 22 日的日報曾報導 Grok 4.7 發布，當時其引數量較 Grok 4.6 增加 40%。文章引述 Artificial Analysis 的評測指出，Grok 5 得分為 60，與 Gemini 4 Neon 並列，比 Grok 4.7 高 25 分。SpaceX 則表示，Grok 5 在其與特斯拉的工程基準測試中超過所有公開模型。

**「使用影響」** River-1-Base 在 Hugging Face 上的權重大小為 5.32 TB，下載及部署者需要考量儲存容量；其開放權重授權也要求衍生模型名稱明確包含「River」。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://x.ai/news/grok-4-7">2026-09-22 — Grok 4.7</a></li>

</ul>
</details>

**標籤**: `#Grok 5`, `#large language models`, `#AI benchmarks`, `#SpaceX`

---

<a id="item-tech-news-6"></a>
### [OpenAI 傳第三季營運虧損 135 億美元，擬於 2027 年上半年上市](https://247wallst.com/investing/2026/12/30/openai-lost-more-money-in-3-months-than-anthropic-has-in-its-entire-history-and-it-still-wants-to-go-public/) ⭐️ 7.0/10

據媒體報導，OpenAI 2026 年第三季營運虧損 135 億美元，包含股權激勵支出，營收約為 100 億美元。報導稱公司仍計畫在 2027 年上半年上市，但財務資料未經審計檔案確認，上市時程也尚未確定。

telegram · zaihuapd · 1月1日 04:56

**「背景」** OpenAI 尚未上市；據報導，公司已於 2026 年 6 月秘密提交首次公開發行（IPO）檔案，但尚無確定的上市日期、發行價格或股票程式碼。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.home.saxo/learn/guides/ipo/openai-ipo-status-valuation-and-investor-considerations">OpenAI IPO : Status, valuation, and investor considerations | Saxo</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#人工智慧行業`, `#企業財務`, `#IPO`

---

<a id="item-tech-news-7"></a>
### [特斯拉首度展示第三代 Optimus 踢足球、搬沙發](https://x.com/Tesla/status/2138675713834365309) ⭐️ 7.0/10

特斯拉首次公開第三代人形機器人 Optimus 的運作影片，展示一對一踢足球及合作抬起三人座沙發。特斯拉表示，所有動作都由機器人透過機載攝影機和本地 AI 算力自主完成，沒有人工遠端操控；這項說法尚無所附資料以外的獨立驗證。馬斯克預計將於 2027 年底開始向外部企業客戶交付。

telegram · zaihuapd · 1月1日 05:58

**「生產與銷售」** 據來源報導，第三代 Optimus 已於 2026 年 10 月在加州佛利蒙工廠啟動早期生產。目前該版本尚未開放銷售，價格也未公佈。

**標籤**: `#humanoid robotics`, `#Tesla Optimus`, `#embodied AI`, `#robot autonomy`

---

<a id="item-tech-news-8"></a>
### [MinerU 將複雜檔案轉為 Markdown 與 JSON](https://github.com/opendatalab/MinerU) ⭐️ 6.0/10

開源專案 MinerU 登上 GitHub 每日趨勢榜，可將 PDF、Office 檔案及掃描影像轉成供大型語言模型工作流程使用的 Markdown 或結構化 JSON。專案稱它能擷取文字、表格、公式與圖片，並支援 OFD、OpenDocument、EPUB 等格式；本次資料未指出有新版本發布，也未提供效能評測。

rss · GitHub Trending - Daily · 1月1日 07:54

**「背景」** 光學字元辨識（OCR）可將掃描檔案或影像中的文字轉為可處理的文字資料。MinerU 的檔案也提供直接透過 Python 解析 PDF、影像及 Office 檔案的方式，無須先啟動伺服器。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/opendatalab/MinerU">GitHub - opendatalab/MinerU: Transforms complex documents ...</a></li>

</ul>
</details>

**標籤**: `#document parsing`, `#OCR`, `#LLM workflows`, `#open source`

---

<a id="item-tech-news-9"></a>
### [TRELLIS.3 引發 3D 生成與遊戲素材討論](https://microsoft.github.io/TRELLIS.3/) ⭐️ 6.0/10

TRELLIS.3 是一個 3D 生成專案，引發使用者對遊戲素材製作與 3D 列印的討論。提供的資料未說明其技術規格或效能；一名留言者表示目前尚無模型權重，但這項說法無法由原始內容確認。

hackernews · lasajar · 1月1日 17:06 · [社群討論](https://news.ycombinator.com/item?id=51148915)

**「背景」** 先前的 TRELLIS 專案使用稱為 Structured LATent（SLAT）的表示法生成 3D 資產，可解碼為網格等不同格式。

**「社群討論」** 一名使用者表示，他以 TRELLIS 2 將圖片轉成遊戲角色，再透過影片與骨架對應製作動畫。另一名開發者則指出，生成的 3D 模型可能面數過高或有細部偏差，通常需要額外工作才能用於遊戲。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://microsoft.github.io/TRELLIS/">TRELLIS : Structured 3 D Latents for Scalable and Versatile...</a></li>

</ul>
</details>

**標籤**: `#3D generation`, `#generative AI`, `#game development`, `#3D printing`

---

<a id="item-tech-news-10"></a>
### [軟體瓶頸在需求而非供給？](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/) ⭐️ 6.0/10

Codemanship 的文章提出一個問題：軟體發展的瓶頸是否在需求，而非生產能力？這個問題引發了關於商業決策、AI 輔助開發與消費者採用應用程式的討論；由於未提供文章全文，其證據和技術分析深度仍難以評估。

hackernews · lokicik · 1月1日 15:43 · [社群討論](https://news.ycombinator.com/item?id=51147917)

**「背景」** 文章摘錄指出，過去一種常見看法認為軟體開發又貴又慢，因此只要降低成本、加快生產，就能滿足未被服務的需求。作者則質疑，如果需求不足，加快程式碼生成也無法憑空創造需求。

**「社群討論」** JohnMakin 分享，自己的職涯經驗中，瓶頸往往是企業決策或外部因素，而非技術；ngriffiths 則認為人們仍對更符合個人需求的軟體有很大需求。simonw 提到，開發一款消費者應用程式的測試版時，部分同事因手機儲存空間不足而不願安裝。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/">What If The Bottleneck Is Software Demand, Not Supply?</a></li>
<li>What If The Bottleneck Is Software Demand, Not Supply? – Codemanship&#x27;s Blog</li>

</ul>
</details>

**標籤**: `#software economics`, `#AI-assisted development`, `#software demand`, `#mobile apps`

---
{% endraw %}
