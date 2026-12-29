---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 從 35 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Google 測試環境遭入侵，兩款 Gemini 模型程式碼被複製](#item-tech-news-1) ⭐️ 8.0/10
2. [摩爾執行緒發布誇娥 3.0 十萬卡叢集](#item-tech-news-2) ⭐️ 7.0/10
3. [Anthropic 移除 Claude 桌面端裝置掃描測試](#item-tech-news-3) ⭐️ 7.0/10
4. [RobbyAnt 完成 60 億元 A 輪融資](#item-tech-news-4) ⭐️ 7.0/10
5. [gln 儲存庫涉及朗蘭茲互反律與大黎曼猜想](#item-tech-news-5) ⭐️ 7.0/10
6. [傳 OpenAI 擬銷售自研晶片，靠廣告支應免費使用者成本](#item-tech-news-6) ⭐️ 7.0/10
7. [Kanti TTS 預覽 254 KB CPU 語音合成模型](#item-tech-news-7) ⭐️ 7.0/10
8. [Telegram 開源 TinyASR，支援 75 種語言](#item-tech-news-8) ⭐️ 7.0/10
9. [SpaceX 申請部署 605 顆 Lunarlink 衛星](#item-tech-news-9) ⭐️ 7.0/10
10. [Sony 更新 PlayStation 隱私政策，納入 AI 訓練用途](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Google 測試環境遭入侵，兩款 Gemini 模型程式碼被複製](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 8.0/10

Google 表示，攻擊者於 12 月 24 日至 25 日入侵託管 Gemini 模型的獨立雲端測試環境，利用涉及員工憑證的漏洞，取得 Gemini 4 Hydrogen 和 Gemini 4 Carbon 兩款模型的程式碼副本。Google 稱已阻斷攻擊者存取，且沒有跡象顯示模型遭篡改，或客戶、使用者及訓練資料遭未授權存取。公司正配合執法部門調查；目前提供的說明未釐清遭複製程式碼的具體內容。

hackernews · acossta · 12月29日 14:16 · [社群討論](https://news.ycombinator.com/item?id=51104011)

**「背景」** 模型程式碼與模型權重不是同一概念：程式碼可包含執行模型的軟體，權重則是模型經訓練取得的引數。目前的說明不足以判定模型權重是否外流。

**「社群討論」** 一位留言者認為 Google 對遭複製內容的描述不夠明確，難以判斷實際外流的是哪部分程式碼；該留言提出的具體可能性仍屬推測。

**標籤**: `#security breach`, `#Google`, `#Gemini`, `#AI infrastructure`

---

<a id="item-tech-news-2"></a>
### [摩爾執行緒發布誇娥 3.0 十萬卡叢集](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

摩爾執行緒發布誇娥 3.0 十萬卡超級智算叢集，宣稱支援超過 10 兆引數的 AI 模型訓練。官方公佈的規格包括 240 EFLOPS AI 算力、25 PB 系統記憶體、350 PB 儲存空間及 185 MW 系統功率，並稱其十萬卡單體液冷超節點執行穩定性超過 95%；這些資料尚無獨立驗證。公司也發布 AI 訓練套件，包括診斷工具 KUAE Insight 和效能模擬工具 SimuMax，並稱支援強化學習常用框架。

telegram · zaihuapd · 12月29日 04:22

**「背景」** 大型 AI 模型的引數量越大，訓練通常需要更多運算與記憶體資源，因此可將工作分散到多張加速卡上進行。液冷則利用液體帶走裝置產生的熱量。

**標籤**: `#摩爾執行緒`, `#AI訓練`, `#智算叢集`, `#液冷`, `#開發者工具`

---

<a id="item-tech-news-3"></a>
### [Anthropic 移除 Claude 桌面端裝置掃描測試](https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner) ⭐️ 7.0/10

Anthropic 表示，已停用並從 Claude 桌面端移除一項未事先公開的反詐欺測試程式碼。測試於 12 月 15 日至 27 日進行，涵蓋不到 10% 的 Free、Pro、Max 和 Ultra 帳戶；公司稱未讀取使用者的聊天、檔案或輸入內容，收集的資料正在刪除。Anthropic 也表示，相關程式碼的範圍一度超出測試所需。

hackernews · frabjoused · 12月29日 11:12 · [社群討論](https://news.ycombinator.com/item?id=51101985)

**「背景」** 這個名為 Umber Finch 的隱藏元件能產生包含 136 個欄位的報告，涵蓋硬體識別資訊、安全開機狀態、網路代理與連線埠資料，以及鍵盤和滑鼠輸入次數；報導指出，實際收集了哪些資料仍未釐清。

**「使用者影響」** 桌面版使用者需更新至最新版本，才能清除相關程式碼。Anthropic 表示，iOS 和 Android 應用中的類似測試也已停用，但程式碼要等後續更新才會移除。

**「社群討論」** 有評論者認為，遠端功能旗標、系統分析和使用行為遙測在桌面產品中並不罕見，因此質疑反應是否過度。另有評論者認為未公開的掃描令人無法接受，並表示已解除安裝桌面版。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://tech.yahoo.com/ai/claude/articles/anthropic-disables-hidden-claude-desktop-150500060.html">Anthropic disables hidden Claude Desktop device-inspection ...</a></li>

</ul>
</details>

**標籤**: `#Anthropic`, `#Claude`, `#privacy`, `#telemetry`, `#desktop software`

---

<a id="item-tech-news-4"></a>
### [RobbyAnt 完成 60 億元 A 輪融資](https://www.reuters.com/world/asia-pacific/ant-group-founded-ai-firm-robbyant-raises-840-million-funding-round-2026-12-29/) ⭐️ 7.0/10

螞蟻集團孵化的 AI 公司 RobbyAnt 宣佈完成 60 億元人民幣（約 8.4 億美元）A 輪融資，超過 20 家策略及財務投資方參與，公司未公佈本輪估值。RobbyAnt 表示，資金將主要用於開發具身原生基礎模型及加快商業化部署；報導未披露模型能力或具體技術進展。

telegram · zaihuapd · 12月29日 05:18

**「背景」** RobbyAnt 成立於 2024 年 12 月，專注為機器人打造通用智慧。具身智慧的目標是讓機器人結合感知與動作，與實體環境互動。

**標籤**: `#具身智慧`, `#機器人`, `#基礎模型`, `#融資`, `#RobbyAnt`

---

<a id="item-tech-news-5"></a>
### [gln 儲存庫涉及朗蘭茲互反律與大黎曼猜想](https://github.com/constantterm/gln) ⭐️ 7.0/10

GitHub 上的 constantterm/gln 儲存庫涉及數域上 GLₙ 的朗蘭茲互反律與大黎曼猜想。這些都是重要的數論問題，但現有資料不足以確認儲存庫是否證明瞭相關猜想。

hackernews · eab- · 12月29日 11:58 · [社群討論](https://news.ycombinator.com/item?id=51102377)

**「背景」** 該儲存庫包含以 Lean 形式化的數學證明。Andrew V. Sutherland 的獨立檢查頁面在 12 月 29 日 15:31 UTC 更新時顯示，8 項檢查中有 5 項透過、1 項仍在執行、2 項未得出結果；檢查結果本身也不能確認形式化敘述是否符合原本的猜想。

**「社群討論」** 一位留言者根據檔案換行方式推測，儲存庫可能與 Alpoge 或其合作者有關，但這項身分推測尚未獲證實。另一位留言者認為，如果結果成立，可能涵蓋多個開放數學問題；這仍是有條件的判斷。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://math.mit.edu/~drew/gln/">Verification files for Lean proofs of Langlands reciprocity ...</a></li>
<li>AI-assisted Langlands proof claim passes five checks without settling what it proves | Superpower Daily</li>

</ul>
</details>

**標籤**: `#Langlands program`, `#number theory`, `#Riemann hypothesis`, `#mathematical research`

---

<a id="item-tech-news-6"></a>
### [傳 OpenAI 擬銷售自研晶片，靠廣告支應免費使用者成本](https://tech.ifeng.com/c/8zEVbgVvwYz) ⭐️ 7.0/10

《金融時報》引述知情人士報導，OpenAI 計畫在 2027 年透過開發客製化模型、擴大廣告業務增收，並可能向第三方銷售自研 AI 晶片，重點開拓網路安全、量化交易和生命科學市場。報導稱，公司預計 2027 年的廣告收入將足以支付全球免費使用者的使用成本，但這仍是預測，晶片銷售也取決於開發進展。

telegram · zaihuapd · 12月29日 06:48

**「背景」** 報導指出，OpenAI 約一半收入來自超過 12 億名個人使用者，另一半來自企業訂閱；多數個人使用者仍免費使用服務。OpenAI 已與博通合作開發自研 AI 晶片一年多；Horizon 8 月 26 日的日報曾報導，OpenAI 公佈了自研推論晶片 Jalapeño 的首批測試結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/jalapeno-first-results/">2026-08-26 — 🤖 OpenAI 公佈自研晶片 Jalapeño 測試結果，能效與延遲領先英偉達現行產品</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#AI chips`, `#advertising`, `#AI business models`

---

<a id="item-tech-news-7"></a>
### [Kanti TTS 預覽 254 KB CPU 語音合成模型](https://kantiai.com/) ⭐️ 7.0/10

Kanti TTS 推出兩款僅需 CPU 的英語語音合成模型預覽版，目前支援一種聲音。Kanti Tiny 大小為 254 KB；Kanti Small 為 5.4 MB，仍在訓練中，開放權重預計近日推出。這些大小包含引擎、字典與規則；模型以 C99 編寫、不進行記憶體配置，輸出為 24 kHz 音訊。

hackernews · saretup · 12月29日 14:34 · [社群討論](https://news.ycombinator.com/item?id=51104266)

**「背景」** 文字轉語音模型可將文字轉成語音，小型模型有機會直接在裝置上執行，不必依賴雲端或 GPU。不過，Kanti 網站展示的 ESP32-C3 範例約需運算 6 秒才能產生 1 秒語音，並非即時合成。

**「社群討論」** 有讀者希望開發者說明模型目前的已知限制、容易出錯的情況，以及訓練新聲音所需的時間，以便評估適用場景。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://kantiai.com/">Kanti AI | Neural speech for microcontrollers</a></li>

</ul>
</details>

**標籤**: `#text-to-speech`, `#embedded-systems`, `#open-source`, `#edge-ai`

---

<a id="item-tech-news-8"></a>
### [Telegram 開源 TinyASR，支援 75 種語言](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram 在 GitHub 與 Hugging Face 發布開源語音辨識庫 TinyASR，提供支援 75 種語言、大小約 30–38 MiB 的 INT4 量化 Zipformer 模型。模型可在手機、電腦及支援 WebAssembly 的瀏覽器上執行，任何人都可免費用於自己的專案。Telegram 創辦人 Pavel Durov 宣稱它在 Hugging Face 所有類別中排名第一，且是這 75 種語言中最好的端側語音轉文字模型；這些說法尚未獲獨立驗證。

telegram · zaihuapd · 12月29日 16:11

**「背景」** INT4 量化以 4 位元儲存模型權重，有助於縮小模型並降低記憶體需求。TinyASR 專案頁指出，30–38 MiB 是模型壓縮後的下載大小，載入記憶體後約佔 40–46 MB。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/dkaraush/tinyasr">GitHub - dkaraush / tinyasr : Lightweight speech recognition library and...</a></li>

</ul>
</details>

**標籤**: `#語音識別`, `#端側人工智慧`, `#模型量化`, `#開源`

---

<a id="item-tech-news-9"></a>
### [SpaceX 申請部署 605 顆 Lunarlink 衛星](https://x.com/SpaceX/status/2137941292189372851/photo/1) ⭐️ 7.0/10

SpaceX 向美國聯邦通訊委員會（FCC）申請部署 605 顆 Lunarlink 衛星，擬為月面活動及往返地月的太空船提供通訊服務；計畫仍處於申請階段。方案包括 288 顆環月衛星，以及 317 顆為星艦等太空船提供中繼的地月空間衛星。環月衛星擬部署於距月面 300 至 1,800 公里的最多 10 個軌道層，另在 300 公里以下設定高解析度成像專用層；每顆衛星約重 2,500 公斤、設計壽命 5 年，計畫由星艦發射，並透過光學鏈路與星鏈網路互聯。

telegram · zaihuapd · 12月29日 16:39

**「背景」** 地月空間指地球與月球之間的空間；依這項方案，SpaceX 的星鏈衛星網路將是資料傳回地球的主要路徑。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://qz.com/spacex-fcc-lunarlink-moon-satellite-network-122926">SpaceX asks the FCC to approve 605-satellite Lunarlink moon ...</a></li>

</ul>
</details>

**標籤**: `#SpaceX`, `#衛星通訊`, `#月球探索`, `#航天基礎設施`

---

<a id="item-tech-news-10"></a>
### [Sony 更新 PlayStation 隱私政策，納入 AI 訓練用途](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html) ⭐️ 6.0/10

據報導，Sony 更新 PlayStation 隱私政策，允許使用玩家的個人資料訓練 AI 模型，且使用者無法選擇退出。現有資料未說明政策的完整適用範圍或具體會使用哪些資料。

hackernews · g0xA52A2A · 12月29日 11:37 · [社群討論](https://news.ycombinator.com/item?id=51102198)

**「背景」** 據相關報導，PlayStation 隱私政策第 10 版將 AI 與機器學習模型的開發及訓練，列為使用個人資訊來營運服務、開發或最佳化介面、遊戲效能及新技術的用途之一。

**「社群討論」** 部分留言者認為，使用者若不同意這類條款變更，應能就主機及已購遊戲取得全額退款。另有留言者質疑，消費者是否真會因這類變更而停止購買。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.makeuseof.com/playstations-new-privacy-policy-lets-sony-train-ai-on-your-data-with-no-way-to-opt-out/">Sony’s PlayStation Privacy Policy uses your personal ... - MUO</a></li>

</ul>
</details>

**標籤**: `#PlayStation`, `#AI training`, `#data privacy`, `#technology policy`

---
{% endraw %}
