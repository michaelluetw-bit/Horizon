---
layout: default
title: "Horizon Summary: 2026-12-19 (ZH)"
date: 2026-12-19
lang: zh
---

> 從 41 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Keycloak 傳出驗證繞過與帳號接管漏洞](#item-tech-news-1) ⭐️ 8.0/10
2. [GPT-Live-1.2 推出全雙工即時影片功能](#item-tech-news-2) ⭐️ 7.0/10
3. [NoModem 聲稱讓 ESP32-S3 不靠資料機晶片使用 LTE](#item-tech-news-3) ⭐️ 7.0/10
4. [文章探討 AI 基準測試的錯誤與可靠性](#item-tech-news-4) ⭐️ 7.0/10
5. [libjpeg-turbo 維護者呼籲受益企業支援](#item-tech-news-5) ⭐️ 7.0/10
6. [Magnolia 推出歐洲營運的免費後量子憑證機構](#item-tech-news-6) ⭐️ 7.0/10
7. [德國透過網路服務商保留 IP 位址措施](#item-tech-news-7) ⭐️ 7.0/10
8. [輝達提議保留海外伺服器所有權並分潤](#item-tech-news-8) ⭐️ 7.0/10
9. [華為擬於 2027 年出貨逾 200 萬顆 AI 晶片](#item-tech-news-9) ⭐️ 7.0/10
10. [輝達要求雲端業者核查下游算力使用者](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Keycloak 傳出驗證繞過與帳號接管漏洞](https://nvd.nist.gov/vuln/detail/cve-2026-127227) ⭐️ 8.0/10

Keycloak 傳出可能導致驗證繞過及帳號接管的漏洞，編號為 CVE-2026-127227。提供的資料未確立受影響版本、利用條件或修補方式。

hackernews · mahmoudimus · 12月17日 20:44 · [社群討論](https://news.ycombinator.com/item?id=50942394)

**「背景」** Keycloak 支援身分代理登入，讓使用者透過外部身分提供者（IdP）進行驗證。該流程會使用驗證工作階段記錄登入狀態。

**「社群討論」** 一名留言者認為問題涉及既有工作階段變更使用者 ID 時，未重新產生工作階段 ID；提供的資料尚無法證實這項解釋。另一名使用者分享，從舊版升級 Keycloak 時，大型 EVENT\_ENTITY 資料表建立索引可能長時間鎖定資料庫；他建議不需保留事件時先清空資料表並設定過期時間，但清空會刪除事件紀錄。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://cert.europa.eu/publications/security-advisories/2026-029/pdf">Critical Vulnerability in Keycloak 2026-12-17 - cert.europa.eu</a></li>

</ul>
</details>

**標籤**: `#Keycloak`, `#authentication`, `#security vulnerabilities`, `#identity management`

---

<a id="item-tech-news-2"></a>
### [GPT-Live-1.2 推出全雙工即時影片功能](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.0/10

隨附的 Telegram 摘要指出，OpenAI 推出 GPT-Live-1.2，讓 ChatGPT 語音功能可同時聽、說及觀看即時影片。據該摘要，iOS 和 Android 使用者可使用相機影片與手機畫面分享，開發者也可透過 API 使用模型及影片功能。摘要稱 Plus、Pro、Business 和 Enterprise 預設使用 GPT-Live-1.2，Free 和 Go 則預設使用 GPT-Live-1.2 Quip；ChatGPT 也新增 15 種語音，總數達 41 種。原始公告內文未隨資料提供，因此上述細節尚無法直接核對。

hackernews · ilkkao · 12月18日 16:04 · [社群討論](https://news.ycombinator.com/item?id=50953208)

**「背景」** 影片理解可以透過擷取錄影中的影格，再交由模型分析；即時多模態互動則讓模型在使用者分享畫面並說話時，接收資訊並即時回應。

**「社群討論」** 一名留言者表示，已將 GPT-Live-1.2 接到自建的 PS5 遊戲助理，讓助理接收 H.264 影片串流並回答遊戲中的問題。另一名使用者則認為，OpenAI 近期音訊模型的對話自然度不如早期版本；這是個人使用感受，並非獨立測試結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-live-1-2/">Introducing GPT‑Live‑1.2 with full-duplex video - OpenAI</a></li>

</ul>
</details>

**標籤**: `#multimodal AI`, `#real-time video`, `#OpenAI`, `#AI agents`

---

<a id="item-tech-news-3"></a>
### [NoModem 聲稱讓 ESP32-S3 不靠資料機晶片使用 LTE](https://github.com/jonathanmuller/NoModem) ⭐️ 7.0/10

NoModem 專案聲稱可讓約 5 美元的 ESP32-S3 在沒有專用資料機晶片或 SIM 卡的情況下使用 LTE。現有資料不足以確認其具體功能、使用條件，或能否在真實行動網路上運作。

hackernews · goodburb · 12月18日 05:40 · [社群討論](https://news.ycombinator.com/item?id=50947421)

**「背景」** ESP32 連線 LTE 通常需要外接行動資料機與 SIM 卡。SoftSIM 可將 SIM 設定檔存為檔案，以軟體取代實體卡，但不代表不需要網路身分憑證。

**「社群討論」** 有評論者質疑此方案能否合法用於正式環境，並指出實驗室測試可能成本不低；也有人擔心它可能幹擾行動網路。另一位評論者認為，可行性取決於無線電能否收發適當頻率，以及處理器是否夠快。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.adafruit.com/2026/12/18/nomodem-lte-on-a-5-esp32-s3-no-modem-chip-no-sim-card/">NoModem, LTE on a $5 ESP32-S3, no modem chip &amp; no SIM card</a></li>
<li><a href="https://circuitdigest.com/news/nomodem-turns-a-5-esp32-s3-into-a-working-4g-lte-cellular-modem-with-no-sim-card">NoModem Turns a $5 ESP32-S3 Into a Working 4G LTE Cellular ...</a></li>

</ul>
</details>

**標籤**: `#ESP32`, `#LTE`, `#embedded systems`, `#wireless security`

---

<a id="item-tech-news-4"></a>
### [文章探討 AI 基準測試的錯誤與可靠性](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

文章〈Lies, Damned Lies, and AI Benchmarks〉探討 AI 基準測試中的錯誤。由於未提供文章內容，無法核實其具體案例與結論。

hackernews · matt\_d · 12月18日 08:44 · [社群討論](https://news.ycombinator.com/item?id=50948647)

**「背景」** AI 基準測試通常用一組共同任務比較模型表現；產品評估則著重模型在特定應用中的表現。文章指出，用公開基準測試取代產品評估來做商業決策，是其關注的問題。

**「社群討論」** 一名讀者指出，程式碼評測若公開測試，模型可能寫出只為透過測試的程式；隱藏測試則可能讓結果受模型猜測測試內容的能力影響。另一名讀者建議利用相同模型與題目的多次執行結果估計雜訊，再以訊噪比判斷基準測試的可靠性。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://hamel.dev/blog/posts/benchmarks/">Lies , Damned Lies , and AI Benchmarks – Hamel’s Blog</a></li>

</ul>
</details>

**標籤**: `#AI benchmarks`, `#model evaluation`, `#coding benchmarks`, `#measurement reliability`

---

<a id="item-tech-news-5"></a>
### [libjpeg-turbo 維護者呼籲受益企業支援](https://github.com/libjpeg-turbo/libjpeg-turbo/discussions/959) ⭐️ 7.0/10

libjpeg-turbo 維護者呼籲受益於這套 JPEG 程式庫的企業考慮支援其維護工作，並請企業衡量他累積 17 年的程式碼維護經驗是否值得回饋。這番呼籲引發了對開源維護能否持續的討論，但現有資料未說明專案已決定採取何種方案。

hackernews · Y-bar · 12月18日 14:18 · [社群討論](https://news.ycombinator.com/item?id=50951802)

**「背景」** libjpeg-turbo 是一套 JPEG 影像編解碼函式庫，利用 SIMD 指令加速 JPEG 圖片的壓縮與解壓縮。專案網站也呼籲受益者透過 GitHub 贊助，以支援軟體持續免費提供及維持廠商中立。

**「社群討論」** 有網友建議對企業提供付費支援或限制貢獻者資格，也有人提議保持程式碼免費，但將測試套件與效能測試作為付費專案。另有網友對維護者稱多年未收到瀏覽器開發者安全回報表示質疑，自述曾於 2024 年回報問題且修正最終合併；這項經驗未經獨立證實。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/libjpeg-turbo/libjpeg-turbo">GitHub - libjpeg-turbo/libjpeg-turbo: Main libjpeg-turbo ...</a></li>
<li><a href="https://www.libjpeg-turbo.org/">libjpeg-turbo | Main / libjpeg-turbo</a></li>

</ul>
</details>

**標籤**: `#libjpeg-turbo`, `#open-source sustainability`, `#software maintenance`, `#JPEG`

---

<a id="item-tech-news-6"></a>
### [Magnolia 推出歐洲營運的免費後量子憑證機構](https://blog.magnolia-ca.eu/hello/) ⭐️ 7.0/10

Magnolia 被介紹為在歐洲營運的免費後量子憑證機構（CA）。現有資料未說明憑證是否已開放簽發、瀏覽器是否信任，或其具體實作方式。

hackernews · toomuchtodo · 12月17日 20:30 · [社群討論](https://news.ycombinator.com/item?id=50942178)

**「背景」** 憑證授權機構（CA）簽發將身分與公開金鑰連結的數位憑證，供 TLS 等系統驗證身分。後量子密碼學旨在抵禦未來量子電腦對現行公開金鑰密碼演演演算法的攻擊。

**「社群討論」** 一位經營 TLS 憑證自動化平臺的使用者表示，希望測試 Merkle Tree Certificates（MTC）與 ML-DSA 憑證的自動化，並期待 Magnolia 開始簽發正式憑證。另有使用者詢問是否會支援 S/MIME，以及是否有透過 ACME 提供免費公開信任憑證的機構；現有討論未提供答案。

**標籤**: `#post-quantum cryptography`, `#certificate authorities`, `#TLS`, `#certificate automation`

---

<a id="item-tech-news-7"></a>
### [德國透過網路服務商保留 IP 位址措施](https://www.bundestag.de/dokumente/textarchiv/2026/kw51-de-ip-adressspeicherung-1245328) ⭐️ 7.0/10

德國已透過由網路服務供應商保留 IP 位址的措施。由於未取得來源內文，目前無法確認保留期限、適用範圍或最終法律狀態。

hackernews · ratio53 · 12月18日 11:30 · [社群討論](https://news.ycombinator.com/item?id=50950000)

**「背景」** 德國聯邦議院曾於 2026 年 6 月討論政府提出的 IP 位址儲存法案。IP 位址用於識別網路連線；網路服務業者的分配紀錄可能有助於將特定時間使用的位址與使用者連結。

**「社群討論」** 一名留言者認為，這項措施可能因歐盟法院對資料保留的既有判例而面臨法律挑戰；這是留言者的法律判斷，並非已確定的結果。另一名留言者則對媒體關注程度低於以往類似爭議表示失望。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.bundestag.de/dokumente/textarchiv/2026/kw26-de-ip-adressen-1191866">Einführung einer IP - Adressspeicherung ... - Deutscher Bundestag</a></li>

</ul>
</details>

**標籤**: `#Data retention`, `#Internet privacy`, `#ISP regulation`, `#Germany`, `#EU law`

---

<a id="item-tech-news-8"></a>
### [輝達提議保留海外伺服器所有權並分潤](https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers?srnd=phx-technology) ⭐️ 7.0/10

彭博社引述知情人士報導，輝達正向雲端服務供應商提出新模式：由輝達保留美國以外資料中心伺服器的所有權，並與供應商分享收入。輝達希望業者承諾多年使用最新的 Vera Rubin 200 晶片；分潤比例將取決於業者向客戶收取的價格，通常按 GPU 每小時租金計算。目前報導僅描述提案，尚不清楚是否已有業者接受。

telegram · zaihuapd · 12月18日 05:00

**「背景」** Horizon 的 8 月 24 日日報曾報導，因記憶體晶片成本上漲，輝達通知大客戶 AI 伺服器價格普遍調漲超過 15%，其中包括搭載 Vera Rubin 晶片的系統。此次報導的則是輝達提出保留伺服器所有權、與雲端服務商分享營收的模式。

**「對雲端業者的影響」** 若採用此模式，雲端服務供應商將需考量多年期使用承諾，以及客戶租用 GPU 的定價如何影響與輝達之間的分潤。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.bloomberg.com/news/articles/2026-08-22/nvidia-customers-notified-about-ai-related-price-hikes-above-15">2026-08-24 — 英偉達通知大客戶 AI 伺服器漲價，漲幅普遍超 15%</a></li>

</ul>
</details>

**標籤**: `#英偉達`, `#雲端計算`, `#GPU`, `#收入分成`

---

<a id="item-tech-news-9"></a>
### [華為擬於 2027 年出貨逾 200 萬顆 AI 晶片](https://www.reuters.com/world/china/huawei-targets-over-2-million-ai-chips-2027-memory-shortage-threatens-goal-2026-12-18/) ⭐️ 7.0/10

路透社引述三名知情人士報導，華為向供應商發出的規劃指引，以 2027 年出貨超過 200 萬顆 AI 晶片為目標，約為 2026 年的兩倍；這並非確定的交付預測。知情人士稱，高頻寬記憶體（HBM）短缺可能使目標落空，華為已要求部分客戶自行準備 HBM，並警告部分產品可能改用較舊的 HBM2、HBM2E 或 LPDDR5 記憶體。

telegram · zaihuapd · 12月18日 10:37

**「背景」** HBM 是 AI 晶片配套使用的高速記憶體。華為輪值董事長徐直軍此前表示，昇騰晶片 2026 年出貨量已超過 100 萬顆。

**標籤**: `#華為`, `#AI 晶片`, `#HBM`, `#供應鏈`

---

<a id="item-tech-news-10"></a>
### [輝達要求雲端業者核查下游算力使用者](https://thenextweb.com/news/nvidia-neoclouds-export-controls-vet-downstream-customers-cnbc) ⭐️ 7.0/10

據報導，輝達要求租用其晶片的雲端公司核查直接客戶之外的下游算力使用者、通報疑似違反出口管制的情況，並在被要求時提供核查紀錄。相關檔案是在美國限制中國企業遠端使用先進 AI 晶片的規則於 11 月 19 日生效後提供的。輝達執行長黃仁勳 12 月 3 日曾在參議院作證時表示，晶片商幾乎不可能知道經過多層轉用後是誰在使用晶片。

telegram · zaihuapd · 12月18日 14:24

**「背景」** Horizon 11 月 17 日的日報曾報導，美國商務部發布暫行最終規則，將先進 AI 晶片與伺服器的出口管制延伸至遠端存取，防止透過第三國資料中心規避限制。黃仁勳 12 月 3 日在參議院作證時表示，晶片商幾乎不可能知道經過多層轉租後的最終使用者是誰。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.reuters.com/legal/litigation/us-issues-rule-protect-advanced-ai-chips-being-accessed-remotely-2026-11-16/">2026-11-17 — US Extends Advanced AI Chip Controls to Remote Access</a></li>

</ul>
</details>

**標籤**: `#Nvidia`, `#export controls`, `#AI chips`, `#cloud computing`

---