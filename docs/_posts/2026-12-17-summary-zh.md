---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

> 從 37 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [傳 Google 與 FTC 和解：支付 10 億美元並允許學校退出 AI 模式](#item-tech-news-1) ⭐️ 8.0/10
2. [美國四州控告 AI 公司，尋求獨立安全監管](#item-tech-news-2) ⭐️ 8.0/10
3. [Oracle 修補免登入遠端執行漏洞 Oracle24Shell](#item-tech-news-3) ⭐️ 8.0/10
4. [Anna&\#x27;s Archive 傳失去伺服器存取權，恐無法繼續營運](#item-tech-news-4) ⭐️ 7.0/10
5. [論文探討將 Unix 動態連結器與 C 函式庫解耦](#item-tech-news-5) ⭐️ 7.0/10
6. [Anthropic：內部平臺約有 4.3 萬個 Claude 智慧代理同時執行](#item-tech-news-6) ⭐️ 7.0/10
7. [Google 推出 Gemini Decision 2 與 Lyria 4](#item-tech-news-7) ⭐️ 7.0/10
8. [OpenAI Jalapeño 測試能效據報達 Nvidia 系統 17.1 倍](#item-tech-news-8) ⭐️ 7.0/10
9. [小米團隊發表低電壓 GaN 射頻功放研究](#item-tech-news-9) ⭐️ 7.0/10
10. [蘋果與美光簽訂 85 億美元美國記憶體生產協議](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [傳 Google 與 FTC 和解：支付 10 億美元並允許學校退出 AI 模式](https://www.reuters.com/business/google-pay-1-billion-let-schools-opt-out-ai-mode-ftc-settlement-2026-12-16/) ⭐️ 8.0/10

據報導，Google 同意支付 10 億美元，並允許學校退出 AI 模式，作為與美國聯邦貿易委員會（FTC）和解的一部分。提供的資料未說明退出方式或和解條件的生效時間。

hackernews · malshe · 12月16日 15:54 · [社群討論](https://news.ycombinator.com/item?id=50921426)

**「背景」** 美國聯邦貿易委員會（FTC）指控 Google 以誤導方式推出 Gemini。留言者指出，爭議涉及未經家長同意向 13 歲以下兒童提供服務，以及兒童線上資料蒐集規範。

**「社群討論」** 留言者 mahboi 表示，案件涉及 Google 未取得家長同意，就向 13 歲以下兒童推出 Gemini。另一位留言者 akersten 認為 FTC 的法律主張薄弱，並指出其中涉及變更兒童資料蒐集方式前的通知要求；這些說法無法從提供的新聞內文核實。

<details><summary>參考連結</summary>
<ul>
<li>Google’s hard stance on AI search in schools just cost it $1 billion - Ars Technica</li>

</ul>
</details>

**標籤**: `#Google`, `#AI regulation`, `#children&\#x27;s privacy`, `#education technology`, `#FTC`

---

<a id="item-tech-news-2"></a>
### [美國四州控告 AI 公司，尋求獨立安全監管](https://www.cnbc.com/2026/12/16/four-states-sue-anthropic-openai-meta-spacex-over-safety-concerns.html) ⭐️ 8.0/10

美國羅德島、肯塔基、新墨西哥及新罕布夏四州總檢察長在羅德島聯邦地區法院起訴多家 AI 公司，指控它們競相開發更先進的模型，卻未妥善處理既有安全問題。被告包括 Anthropic、OpenAI、Meta、SpaceX、Alphabet，以及中國的阿里巴巴、DeepSeek、月之暗面和智譜。四州要求法院強制實施獨立安全監管、認定公司須為模型造成的損害負責，並保護檢舉人。他們也申請初步禁令，要求在美國公司證明系統足夠安全前，禁止其訓練或發布前沿模型；這些目前仍是訴訟請求，結果尚不確定。

telegram · zaihuapd · 12月16日 15:33

**「法律背景」** 初步禁令是訴訟期間可向法院申請的暫時性命令，是否核發由法院決定，並不等同於對案件實體爭議作出最終裁決。

**標籤**: `#AI 安全`, `#人工智慧監管`, `#法律訴訟`, `#前沿模型`

---

<a id="item-tech-news-3"></a>
### [Oracle 修補免登入遠端執行漏洞 Oracle24Shell](https://thehackernews.com/2026/12/24-year-old-oracle24shell-database-flaw.html) ⭐️ 8.0/10

據報導，Oracle 已修補 XML DB 中的 CVE-2026-127507（Oracle24Shell）：攻擊者無須登入即可透過網路執行伺服器命令，CVSS 評分為 9.8。漏洞源自 HTTP 認證標頭解析時的整數下溢與越界寫入，也可透過預設使用 1521 埠的資料庫監聽器觸發，且不會留下常規登入失敗稽核紀錄。受影響版本包括 19.3 至 19.32、21.3 至 21.24，以及 23.4.0 至 23.26.3，包含 Free 版。目前尚未發現明確的在野利用，但已有技術分析與第三方利用程式碼流出。

telegram · zaihuapd · 12月16日 16:25

**「背景」** 此漏洞的底層缺陷也存在於 Oracle 9.2、10.2 等已停止支援的版本，這些版本已不再獲得官方常規修補。不同版本的觸發途徑與完整利用鏈所需的偏移量有所差異。

**「管理員應對」** 管理員應將 19c 與 23ai 分別更新至 19.33 和 23.26.4 以上版本，21c 則應安裝 12 月修補程式，並限制對 1521 埠的存取。報導指出，已停止支援的舊版也有同源缺陷，但不再獲得官方常規修補，應升級至受支援版本或嚴格限制網路存取。

**標籤**: `#Oracle Database`, `#remote code execution`, `#vulnerability management`, `#database security`

---

<a id="item-tech-news-4"></a>
### [Anna&\#x27;s Archive 傳失去伺服器存取權，恐無法繼續營運](https://annas-archive.gl/) ⭐️ 7.0/10

Hacker News 一則留言轉述的宣告指出，Anna&\#x27;s Archive 疑似因執法行動而失去伺服器存取權，志工團隊雖然平安，但無法存取伺服器與資料，因此無法繼續營運，且服務可能就此終止。宣告稱，多數資料已有志工及少數公司備份；事件原因及是否永久停止營運目前仍不確定。

hackernews · jarboot · 12月16日 18:58 · [社群討論](https://news.ycombinator.com/item?id=50924202)

**「背景」** Anna&\#x27;s Archive 於 2022 年推出，是一個影子圖書館搜尋引擎，索引 Z-Library、Sci-Hub 和 Library Genesis 等來源的資料，並提供通往第三方來源的連結。

**「社群討論」** 一名留言者表示，自己曾因備份用的種子檔分類不夠細緻，難以選擇願意分享的內容，因而放棄協助散佈。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Anna&#x27;s_Archive">Anna&#x27;s Archive - Wikipedia</a></li>

</ul>
</details>

**標籤**: `#digital preservation`, `#online libraries`, `#file sharing`, `#internet governance`

---

<a id="item-tech-news-5"></a>
### [論文探討將 Unix 動態連結器與 C 函式庫解耦](https://arxiv.org/abs/2612.23815) ⭐️ 7.0/10

一篇論文探討將 Unix 動態連結器與 C 函式庫解耦的做法，引發對二進位程式可攜性與動態載入的討論。現有資料未提供論文的實作細節或測試結果，因此無法確認其相容性或效益。

hackernews · mfrw · 12月16日 14:01 · [社群討論](https://news.ycombinator.com/item?id=50919789)

**「背景」** 動態連結器負責在程式執行時載入所需的共享函式庫並解析符號；C 函式庫則提供程式常用的標準介面。兩者若緊密耦合，執行檔的相容性可能受到目標系統所用 C 函式庫的限制。

**「社群討論」** 評論者 JdeBP 認為，Windows 的 NTDLL 及其 Native API 與這項工作有類似的分層考量，應被列為先前研究。另一位評論者推測，解耦可能讓可攜式執行檔更容易實現，甚至跨不同 Unix 系統運作，但這項可能性未獲現有資料證實。

**標籤**: `#dynamic linking`, `#Unix`, `#C library`, `#binary portability`

---

<a id="item-tech-news-6"></a>
### [Anthropic：內部平臺約有 4.3 萬個 Claude 智慧代理同時執行](https://www.anthropic.com/institute/scaling-agents) ⭐️ 7.0/10

Anthropic 報告稱，截至 2026 年 10 月，公司最常用的內部代理平臺上約有 4.3 萬個 Claude 智慧代理同時執行，約為同期 5,300 名員工的八倍；其中約四分之三以至少 10 個為一組協作。公司表示，從 3 月到 10 月，代理成功處理複雜開放性工作的比例從 5% 升至 41%，但來源未說明評測方法或是否經過獨立驗證。在一項模擬 AI 研發的測試中，Anthropic 稱 20 個代理組成的團隊，只花約一半時間就達到 5 個代理團隊對模型訓練步驟的加速效果。

telegram · zaihuapd · 12月16日 03:55

**「背景」** AI 智慧代理是以模型為核心、能依目標執行多步驟任務並使用工具的軟體；多代理協作則讓多個代理分工處理任務。代理數量反映的是運作中的軟體個體，不能直接等同於人員數量或全職工作量。

**標籤**: `#Anthropic`, `#AI 智慧體`, `#多智慧體協作`, `#AI 研發`

---

<a id="item-tech-news-7"></a>
### [Google 推出 Gemini Decision 2 與 Lyria 4](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2) ⭐️ 7.0/10

Google 推出決策模型 Gemini Decision 2，據稱提升多模態與長文字判斷準確率，並縮短批次評估時間：Artificial Analysis 決策指數由前代的 66 分升至 79 分，API 端到端延遲降至 120 至 170 毫秒。單次請求可針對同一份材料評估數百個問題，共享輸入只計費一次；輸入價格維持每百萬 Token 0.10 美元，輸出免費。Google 同日推出音樂模型 Lyria 4，可依時間軸規劃速度、配器與歌詞，生成長 45 秒至 5 分鐘、取樣率 48 kHz 的歌曲。使用者可透過對話指令修改區域性歌詞或樂器、保留原唱重編伴奏，也可將 15 秒哼唱擴充套件成完整歌曲。

telegram · zaihuapd · 12月16日 05:08

**「背景」** Gemini Decisions API 先前由 Gemini Decision 1 驅動，可對文字、圖片、音訊、影片與 PDF，一次處理最多 1,000 個是非題、選擇題或評分準則問題。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/">Gemini Decisions API: Fast multimodal decisions</a></li>

</ul>
</details>

**標籤**: `#Gemini Decision 2`, `#Lyria 4`, `#多模態 AI`, `#音樂生成`

---

<a id="item-tech-news-8"></a>
### [OpenAI Jalapeño 測試能效據報達 Nvidia 系統 17.1 倍](https://x.com/SemiAnalysis_/status/2132922319513239687) ⭐️ 7.0/10

SemiAnalysis 稱，OpenAI 將首款自研晶片 Jalapeño 提交至 AgentX 測試，在特定條件下的每瓦效能約為 Nvidia Vera Rubin NVL72 的 17.1 倍。測試使用 Meta 開源模型 Muse Spark Open 816B：Jalapeño 每百萬瓦可處理約每秒 2,210 萬個 token，NVL72 約為 129 萬個；兩者的第 90 百分位端到端延遲分別為 4.36 秒及 4.39 秒。這是單一測試與模型的結果，現有資訊不足以判斷優勢能否推及其他情境。

telegram · zaihuapd · 12月16日 07:26

**「背景」** AI 推論是模型處理輸入並產生輸出的過程，token 是模型處理文字的基本單位。每兆瓦每秒 token 數衡量吞吐量相對於用電功率的效率；P90 端到端延遲則是 90% 的延遲測量值不超過的時間。

**標籤**: `#AI accelerators`, `#OpenAI`, `#Nvidia`, `#inference efficiency`

---

<a id="item-tech-news-9"></a>
### [小米團隊發表低電壓 GaN 射頻功放研究](https://card.weibo.com/article/m/show/id/2309405376796341698849) ⭐️ 7.0/10

小米表示，其手機射頻團隊與蘇州能訊高能半導體、香港科技大學合作的論文入選 IEDM 2026，介紹覆蓋 U6G 候選頻段 6.425–7.125 GHz 的氮化鎵（GaN）射頻功率放大器。在 10V 供電、連續波測試條件下，該晶片達到 57% 功率附加效率及 39 dBm 飽和輸出功率；來源未提供調變訊號測試或手機整合結果。

telegram · zaihuapd · 12月16日 13:37

**「背景」** 射頻功率放大器負責放大無線發射訊號，再由天線送出。傳統氮化鎵功放的工作電壓較高，較難配合手機的供電條件。

**「實際影響」** 這項低電壓設計針對傳統 GaN 功放電壓較高、難以適配手機供電的問題，但目前尚無證據顯示已整合至手機產品。

**標籤**: `#RF power amplifiers`, `#GaN`, `#6G`, `#mobile hardware`

---

<a id="item-tech-news-10"></a>
### [蘋果與美光簽訂 85 億美元美國記憶體生產協議](https://www.macrumors.com/2026/12/16/apple-strikes-us-memory-deal/) ⭐️ 7.0/10

蘋果與美光宣佈達成 85 億美元協議，美光計畫從 2028 年起，在維吉尼亞州馬納薩斯工廠為蘋果生產 LPDDR5X 記憶體，供未來的 5G 資料機使用，生產預計持續至下個十年。這些記憶體將針對蘋果自研的行動網路資料機設計；該工廠將成為美國首座以 1-alpha 製程生產 LPDDR5X 的設施。美光另將至少投入 10 億美元擴建工廠，使其在維吉尼亞州的投資總額超過 35 億美元，專案預計支援逾 3,100 個工作職位。

telegram · zaihuapd · 12月16日 15:15

**「背景」** 行動資料晶片負責與行動網路通訊，LPDDR5X 則是一種低功耗動態隨機存取記憶體。Horizon 9 月 17 日的日報曾報導，蘋果在 iPhone 18 Pro 系列推出自研 C2 行動資料晶片。

**「社群討論」** 有讀者認為，建立本地供應鏈有助降低對其他國家的依賴，但也指出建廠需要時間。另一位讀者質疑，這項協議僅涉及資料機記憶體，不代表蘋果大多數晶片的供應鏈都已轉移至美國。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.bilibili.com/video/BV1oZeA6fERD">2026-09-17 — 🍏 極客灣：蘋果最強 2nm 手機晶片來了</a></li>

</ul>
</details>

**標籤**: `#蘋果`, `#美光`, `#LPDDR5X`, `#半導體供應鏈`

---