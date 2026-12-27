---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 從 35 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [SK 海力士提前量產 HBM4E，八層 32 GB 版本先行](#item-tech-news-1) ⭐️ 8.0/10
2. [JSON Huang：在 GPU 上解析 JSON 的演演演演算法](#item-tech-news-2) ⭐️ 7.0/10
3. [SHA-512 新碰撞攻擊針對縮減至 38 步的版本](#item-tech-news-3) ⭐️ 7.0/10
4. [小紅書推出小工具 CLI，支援 AI Agent 開發與提審](#item-tech-news-4) ⭐️ 7.0/10
5. [Nvidia AI 晶片佔全球 EUV 產能估達 6%–9%](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI 宣稱 AI 證明 BSD 猜想更強形式](#item-tech-news-6) ⭐️ 7.0/10
7. [Google DeepMind 開始為 Gemini 部署密碼分析防護](#item-tech-news-7) ⭐️ 7.0/10
8. [以靜態網站託管 Git 儲存庫](#item-tech-news-8) ⭐️ 6.0/10
9. [Agent Reach 讓 AI 代理搜尋多平臺內容](#item-tech-news-9) ⭐️ 6.0/10
10. [Asahi Linux 發布 Linux 7.4 進度報告](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [SK 海力士提前量產 HBM4E，八層 32 GB 版本先行](https://www.bloomberg.com/news/articles/2026-12-27/sk-hynix-starts-mass-output-of-hbm4e-early-amid-samsung-rivalry) ⭐️ 8.0/10

SK 海力士宣佈完成 HBM4E 開發，並比原定計畫提前啟動量產，首款產品為八層堆疊的 32 GB 版本。該公司表示，新產品每針腳傳輸速率超過 16 Gbps，能效較 HBM4 提升逾 20%。產品採用第六代 10 奈米級製程 DRAM、12 奈米基底晶片及 Advanced MR-MUF 封裝。

telegram · zaihuapd · 12月27日 06:06

**「背景」** HBM 是以垂直堆疊記憶體晶片提供高頻寬的 DRAM，常用於 AI 加速器。SK 海力士先前已於 6 月開始送樣 12 層、48 GB 的 HBM4E 版本。

**標籤**: `#HBM4E`, `#AI 硬體`, `#儲存晶片`, `#半導體制造`

---

<a id="item-tech-news-2"></a>
### [JSON Huang：在 GPU 上解析 JSON 的演演演演算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

作者提出 JSON Huang 演演演算法，分享如何在 GPU 上解析 JSON，並藉此展示其專案 pleasant。作者表示正嘗試最佳化解析器，希望在吞吐量和能源效率上超越 simdjson，但目前提供的資料沒有基準測試結果。

hackernews · matthewmatthew · 12月27日 16:51 · [社群討論](https://news.ycombinator.com/item?id=51075712)

**「背景」** JSON 解析是將 JSON 格式的文字轉換成可供程式處理的資料結構。GPU 適合平行處理大量工作，但解析文字時，部分操作可能依賴前面字元的結果。

**「社群討論」** 一位留言者認為，小型檔案的 GPU 啟動與資料傳輸成本可能抵消效益，建議測量大型檔案與批次處理的效能門檻。另一位留言者表示，其 StringZilla v6 候選版本已有支援 NVIDIA、AMD 和 Apple GPU 的 JSON 解析後端。

**標籤**: `#JSON parsing`, `#GPU computing`, `#parallel algorithms`, `#performance benchmarking`

---

<a id="item-tech-news-3"></a>
### [SHA-512 新碰撞攻擊針對縮減至 38 步的版本](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

社群討論指出，一項新研究針對縮減至 38 步的 SHA-512 尋找碰撞，並稱已能實際找到碰撞。完整的 SHA-512 有 80 步；現有資料未顯示完整版本已遭破解，也不足以獨立確認研究結果。

hackernews · quantumauditlab · 12月27日 11:10 · [社群討論](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是 SHA-2 雜湊函式家族中的 64 位元成員。碰撞指兩筆不同輸入產生相同的雜湊值。

**「社群討論」** 留言者 xyzmrm 稱，找到一個 38 步碰撞約需 1,479 個 V100 小時；這項成本估計目前僅有留言佐證。

<details><summary>參考連結</summary>
<ul>
<li>New Collision Attacks on SHA-512</li>

</ul>
</details>

**標籤**: `#SHA-512`, `#cryptography`, `#hash functions`, `#security research`

---

<a id="item-tech-news-4"></a>
### [小紅書推出小工具 CLI，支援 AI Agent 開發與提審](https://miniapp-sandbox.xiaohongshu.com/minitool/guide/docs/agent-setup) ⭐️ 7.0/10

據訊息，小紅書推出官方小工具 CLI「redminitool v0.2.2」，並提供開源 Skill 和 MCP Server，支援掃碼登入、本機模擬、真機預覽及上傳提審。小工具容器內建 DeepSeek 等大模型介面，無須 API Key，也不向開發者收取 Token 費用，但目前仍須獲得內測白名單資格才能使用。

telegram · zaihuapd · 12月27日 02:23

**「背景」** 官方檔案建議先在專案中安裝或沿用 CLI，再執行 redminitool setup，並檢查實際的 Skill 版本與安裝結果。

**「使用影響」** 開發者首次發布時須選定免費或付費模式，上線後無法切換；個人實名帳號可申請開通付費與讚賞功能。據來源實測，CLI 不支援站內搜尋或抓取筆記文案。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://miniapp-sandbox.xiaohongshu.com/minitool/guide/docs/agent-setup.md">miniapp-sandbox.xiaohongshu.com</a></li>

</ul>
</details>

**標籤**: `#小紅書`, `#AI Agent`, `#開發者工具`, `#MCP`, `#小程式`

---

<a id="item-tech-news-5"></a>
### [Nvidia AI 晶片佔全球 EUV 產能估達 6%–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 估計，Nvidia 的 AI 晶片佔全球極紫外光（EUV）產能的 6%–9%，高於 2023 年的約 1%。提供的資料未說明估算方法，因此難以評估結果的可靠性。

hackernews · acossta · 12月27日 13:29 · [社群討論](https://news.ycombinator.com/item?id=51073598)

**「背景」** EUV 微影是用於大規模製造高精度處理器的製程。

**「社群討論」** 一名讀者擔心，EUV 裝置依賴單一荷蘭供應商可能形成供應鏈弱點；這是讀者的看法，並非該估算的結論。

**標籤**: `#AI hardware`, `#EUV lithography`, `#semiconductor manufacturing`, `#Nvidia`, `#supply chains`

---

<a id="item-tech-news-6"></a>
### [OpenAI 宣稱 AI 證明 BSD 猜想更強形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI 宣稱，其內部 AI 已證明伯奇與斯溫納頓－戴爾猜想（BSD 猜想）的更強形式，結果已發布於 GitHub，但證明仍待獨立審查與驗證。據報導，模型在過程中提出兩套新數學理論，其中一套有四篇配套長文；倫敦數學教授 Abhishek Saha 認為，這顯示出類似遞迴自我改進的跡象。

telegram · zaihuapd · 12月27日 13:53

**「背景」** BSD 猜想是七大千禧年大獎難題之一。OpenAI 先前於 12 月 19 日提出較弱形式的證明，較強形式的結果在六天後發布；兩份證明都尚待驗證。

**標籤**: `#人工智慧`, `#數學研究`, `#BSD猜想`, `#自動定理證明`

---

<a id="item-tech-news-7"></a>
### [Google DeepMind 開始為 Gemini 部署密碼分析防護](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 7.0/10

Google DeepMind 宣佈，已開始為 Gemini 的 Carbon 和 Neon 模型部署密碼分析防護，並將更新生成式 AI 禁止使用政策，禁止利用模型削弱廣泛使用的加密方案。公司表示，開發者仍可使用 Gemini 進行後量子加密遷移與安全審查，教學及數學證明生成也不受影響。

telegram · zaihuapd · 12月27日 16:20

**「背景」** 密碼分析是研究加密方案安全性的方法；後量子密碼學則旨在抵禦量子電腦可能帶來的威脅。美國機構此前曾呼籲加快向後量子加密遷移。

**「影響」** DeepMind 預計防護只會影響極少數特定請求，但承認可能誤拒正常請求，並表示正改進防護以減少誤報。

**標籤**: `#Google DeepMind`, `#Gemini`, `#AI 安全`, `#密碼分析防護`, `#後量子密碼學`

---

<a id="item-tech-news-8"></a>
### [以靜態網站託管 Git 儲存庫](https://simonwillison.net/2026/Dec/27/git-repos-static/) ⭐️ 6.0/10

Alex Chan 將公開專案從 GitHub 遷移到自行管理的靜態網站託管空間。這種做法利用 Git 的 HTTP「dumb protocol」，以靜態檔案提供唯讀的儲存庫副本。

rss · Simon Willison · 12月27日 12:25

**「背景」** Git 的 dumb protocol 允許伺服器直接提供儲存庫的 .git 目錄，不需要在伺服器上執行 Git 專用程式。

<details><summary>參考連結</summary>
<ul>
<li>Publishing Git repos with a static site generator – alexwlchan</li>

</ul>
</details>

**標籤**: `#Git`, `#static hosting`, `#open source`, `#self-hosting`

---

<a id="item-tech-news-9"></a>
### [Agent Reach 讓 AI 代理搜尋多平臺內容](https://github.com/Panniantong/Agent-Reach) ⭐️ 6.0/10

開源命令列工具 Agent Reach 宣稱可讓 AI 代理讀取及搜尋 YouTube、Reddit、GitHub、B 站與小紅書等平臺，無須支付 API 費用。本機版採 MIT 授權，支援 Python 3.10 以上，專案稱可接入 Claude Code、Codex、Cursor 等代理，涵蓋 14 個渠道。另有免安裝的付費雲端版，專案稱支援超過 60 個資料來源；上述能力尚無獨立驗證。

rss · GitHub Trending - Daily · 12月27日 10:52

**「背景」** 一般網頁搜尋可能只能找到部分社群內容，或難以取得需要登入的貼文、影片字幕及完整討論。Agent Reach 的目標是讓代理能進一步讀取這些資料，而不只是搜尋標題。

**「使用影響」** 本機版使用者可能需要自行登入平臺帳號；使用 ChatGPT 或 Claude 網頁與 App 的使用者，則可依專案說明手動設定雲端版的遠端 MCP 位址並完成 OAuth 授權。雲端版按量計費，專案稱僅在呼叫成功時扣費。

**標籤**: `#AI agents`, `#CLI tools`, `#open source`, `#web access`

---

<a id="item-tech-news-10"></a>
### [Asahi Linux 發布 Linux 7.4 進度報告](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 6.0/10

Asahi Linux 發布了 Linux 7.4 進度報告，涉及 Apple Silicon 硬體上的 Linux 支援。現有資料未說明此次的具體功能改進或支援範圍。

hackernews · hjun1052 · 12月27日 10:13 · [社群討論](https://news.ycombinator.com/item?id=51072336)

**「背景」** Asahi Linux 先前的 Linux 7.0 進度報告指出，M3 的 Linux 支援已大致達到 M1 首個 Asahi Linux alpha 版本的水準，但當時還不能透過 Asahi 安裝程式在 M3 裝置上安裝。

**「社群討論」** 有讀者稱讚報告對 Apple 觸控板 Taptic Engine 運作方式的詳細解說；另一位讀者則對取樣率相關逆向工程所需的知識與細節印象深刻。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://asahilinux.org/2026/04/progress-report-7-0/">Progress Report : Linux 7 .0 - Asahi Linux</a></li>

</ul>
</details>

**標籤**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware reverse engineering`

---
{% endraw %}
