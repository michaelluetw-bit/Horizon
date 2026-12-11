# Horizon 每日快遞 - 2026-12-12

> 從 35 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [GPT-6.3 Astra：網友討論音訊與長時任務](#item-tech-news-1) ⭐️ 8.0/10
2. [社群引述 HashiCorp 更新：HCP Terraform 服務仍暫停](#item-tech-news-2) ⭐️ 8.0/10
3. [orjson 被發現存在尚未修補的重大漏洞](#item-tech-news-3) ⭐️ 8.0/10
4. [輝達擬保留部分海外 AI 晶片所有權](#item-tech-news-4) ⭐️ 7.0/10
5. [OpenAI 關聯公司在上海設立全資子公司](#item-tech-news-5) ⭐️ 7.0/10
6. [Home Assistant 緊急更新，舊版雲端遠端存取將關閉](#item-tech-news-6) ⭐️ 7.0/10
7. [文章指控 Amodei 借 TRACE Act 打擊開放權重模型](#item-tech-news-7) ⭐️ 6.0/10
8. [報導：英國警方對行動人士使用手機資料擷取技術](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenFace 自稱永久儲存開源 AI 模型](#item-tech-news-9) ⭐️ 6.0/10
10. [護照與移民系統遭入侵報導引發討論](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [GPT-6.3 Astra：網友討論音訊與長時任務](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 8.0/10

社群討論指出，GPT-6.3 Astra 可直接處理音訊 token，並新增可持續運作長達 24 小時的「persistent」運算模式；一則留言提醒，該模式成本較高，也不一定能帶來更好的結果。另一位網友引用內容稱，ChatGPT Plus、Pro 和 Business 使用者的用量將增為三倍，API 標準與快速模式的服務速度也將提高 25%。由於未提供原始公告內容，這些功能、用量與速度說法尚無法從來源直接核實。

hackernews · sfkgtbor · 12月11日 18:57 · [社群討論](https://news.ycombinator.com/item?id=50857431)

**「背景」** Horizon 的 11 月 18 日摘要曾報導，OpenAI 推出供高難度專案使用的 GPT-6.2 Astra，並透過 API 提供服務。GPT-6.3 Astra 是這個系列的後續版本。

**「社群討論」** 一位網友認為，persistent 模式值得關注，因為使用者先前常抱怨 GPT-6.2 Astra 會在完成工作前停止；但討論未提供足夠證據，證明新模式已解決這個問題。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/">2026-11-18 — OpenAI introduces GPT-6.2 Astra and Sol</a></li>

</ul>
</details>

**標籤**: `#large language models`, `#multimodal AI`, `#AI agents`, `#model inference`

---

<a id="item-tech-news-2"></a>
### [社群引述 HashiCorp 更新：HCP Terraform 服務仍暫停](https://twitter.com/GergelyOrosz/status/2131369752366821563) ⭐️ 8.0/10

一名社群成員引述 HashiCorp 論壇更新指出，HCP Terraform 環境遭未經授權存取，少數客戶受到影響，且已接獲直接通知。引述內容表示，服務仍在暫停中，HashiCorp 正進行安全強化，以準備恢復服務；資料外洩範圍和技術細節尚不清楚。這項引述若屬實，則「44 小時未更新」的標題已過時。

hackernews · frostbyte64 · 12月11日 13:44 · [社群討論](https://news.ycombinator.com/item?id=50852885)

**「事件背景」** HCP Terraform 是 HashiCorp 的託管式基礎設施管理平臺，前身為 Terraform Cloud。Horizon 12 月 10 日的日報曾報導該環境遭未經授權存取，當時存取範圍及客戶機密是否外洩仍不明；此次更新則稱少數客戶受影響。

**「社群討論」** 部分使用 Terraform 的留言者批評 HashiCorp 溝通不足，擔心資料是否外洩；其中一人表示，其公司未收到直接通知，若非在網路上看到事件便不會知情。另一名留言者稱，團隊已稽核 Terraform 呼叫紀錄，並因缺少完善的狀態檔備份而面臨困難。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844">HCSEC-2026-64 - Security Update Regarding HashiCorp CI Systems...</a></li>
<li><a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844">2026-12-10 — HashiCorp Reports Unauthorized Access to HCP Terraform</a></li>

</ul>
</details>

**標籤**: `#HashiCorp`, `#Terraform`, `#security breach`, `#cloud infrastructure`

---

<a id="item-tech-news-3"></a>
### [orjson 被發現存在尚未修補的重大漏洞](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/) ⭐️ 8.0/10

Trail of Bits 表示，其在 Python/C JSON 解析函式庫 orjson 中發現重大漏洞，但未能促使維護者發布修補版本。對於使用 orjson 處理不可信 JSON 的應用程式，作者建議立即採取行動：移除 orjson，或改用 Trail of Bits 新建立的分支 meteorjson。來源未說明漏洞的具體機制。

rss · Simon Willison · 12月11日 08:30

**「間接依賴」** vLLM、Streamlit 等套件都依賴 orjson，因此應用程式即使沒有直接選用它，也可能透過其他套件引入這個 JSON 函式庫。

**「影響」** 開發者也應檢查軟體與函式庫的間接依賴，因為 vLLM、AutoGPT、Streamlit 和 DSPy 等專案都依賴 orjson。

**標籤**: `#orjson`, `#security vulnerabilities`, `#Python`, `#JSON parsing`, `#supply chain security`

---

<a id="item-tech-news-4"></a>
### [輝達擬保留部分海外 AI 晶片所有權](https://www.reuters.com/business/us-lawmakers-grill-nvidia-ceo-classified-intelligence-briefing-2026-12-10/) ⭐️ 7.0/10

輝達執行長黃仁勳在美國眾議院閉門聽證會上表示，公司計畫保留交付給部分海外雲端服務商的 AI 晶片所有權，並定期檢查，防止晶片被轉運至中國。目前尚不清楚計畫的適用範圍及實施細節。美國眾議院情報委員會民主黨領袖吉姆・海姆斯認為，這項措施來得太遲，力度也不夠。

telegram · zaihuapd · 12月11日 01:56

**「背景」** Horizon 的 11 月 25 日日報曾報導，美國商務部將 Megaspeed 與另外六家東南亞企業列入貿易黑名單，理由是這些企業存在將先進運算產品轉移給未獲授權使用者的重大風險；當時轉移行為尚未獲證實。

**「影響」** 若計畫實施，部分海外雲端服務商使用的輝達 AI 晶片將仍由輝達持有，並須接受定期檢查。美國與新加坡有關部門正調查輝達前客戶 Megaspeed 是否涉嫌向中國走私先進晶片。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.bloomberg.com/news/articles/2026-11-24/singapore-won-t-be-conduit-to-skirt-us-chip-curbs-wong-says">2026-11-25 — 新加坡調查 Megaspeed 晶片交易，拒當管制規避通道</a></li>

</ul>
</details>

**標籤**: `#Nvidia`, `#AI chips`, `#export controls`, `#cloud infrastructure`

---

<a id="item-tech-news-5"></a>
### [OpenAI 關聯公司在上海設立全資子公司](https://www.stcn.com/article/detail/4376828.html) ⭐️ 7.0/10

媒體報導，OpenAI 旗下的 OAI International, Inc. 全資持有奧鏈（上海）供應鏈管理有限公司，為 OpenAI 在中國設立的首家實體公司。該公司於 2026 年 10 月 12 日註冊成立，認繳資本為人民幣 50 萬元，登記業務包括供應鏈管理、軟體開發及貨物進出口；登記資料未說明實際營運規模或具體產品計畫。

telegram · zaihuapd · 12月11日 07:15

**「背景」** 認繳資本是股東承諾出資的金額，與實際繳入的資本不同；工商登記所列的經營範圍，也不代表相關業務已實際開展。

**標籤**: `#OpenAI`, `#China`, `#AI industry`, `#supply chain`

---

<a id="item-tech-news-6"></a>
### [Home Assistant 緊急更新，舊版雲端遠端存取將關閉](https://ourl.co/155675) ⭐️ 7.0/10

Home Assistant 發布 2026.12.2 緊急安全更新，以處理所依賴的 orjson 開源函式庫漏洞；新版改用由安全公司維護的臨時分支。使用 2026.12.1 及更早版本的使用者，其 Home Assistant Link 雲端遠端存取將被強制關閉；使用者需將 Core 與 Supervisor 均升級至 2026.12.2。

telegram · zaihuapd · 12月11日 11:27

**「背景」** orjson 是處理 JSON 資料的 Python 函式庫，也是 Home Assistant 的相依套件。Home Assistant Link 是遠端存取服務，前身名稱為 Home Assistant Cloud。

**「使用者影響」** 遠端存取關閉後，使用者可在 Nabu Casa 帳號頁面暫時重新啟用，或透過本機存取例項完成升級後，再開啟遠端存取。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://community.home-assistant.io/t/critical-security-update-in-home-assistant-2026-12-2/1039184">Critical security update in Home Assistant 2026.12.2</a></li>

</ul>
</details>

**標籤**: `#Home Assistant`, `#安全更新`, `#orjson`, `#智慧家居`

---

<a id="item-tech-news-7"></a>
### [文章指控 Amodei 借 TRACE Act 打擊開放權重模型](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants) ⭐️ 6.0/10

一篇文章指控 Anthropic 執行長 Dario Amodei 想透過 TRACE Act 削弱開放大型語言模型，引發對開放權重模型可能受到限制的討論。不過，提供的資料未說明 TRACE Act 的具體條文，也不足以證實文章標題對 Amodei 意圖的指控。

hackernews · theorchid · 12月11日 12:28 · [社群討論](https://news.ycombinator.com/item?id=50852005)

**「背景」** 開放權重模型公開訓練後的模型權重，讓使用者能自行下載和執行，但不一定公開訓練資料與程式碼。Horizon 的 7 月 29 日日報曾報導，Amodei 表示不反對開放權重模型，但支援出口管制與安全測試，並對中國 AI 發展表示憂慮。

**「社群討論」** 有留言者擔心法案會限制開放權重模型，並尋找可支援的反對組織；另一位留言者自稱曾向參議院工作小組幕僚表達反對，並表示不確定這項構想實際獲得多少支援。另有留言者認為中國的開放權重模型已接近約半年前的前沿水準，但這是個人看法，資料未提供效能驗證。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://techcrunch.com/2026/07/27/anthropics-dario-amodei-responds-doesnt-oppose-open-weight-models-but-fears-chinese-ai/">2026-07-29 — 🤖 Anthropic CEO Dario Amodei 澄清：不反對開放權重模型，但擔憂中國 AI</a></li>

</ul>
</details>

**標籤**: `#AI policy`, `#open-weight models`, `#Anthropic`, `#AI regulation`

---

<a id="item-tech-news-8"></a>
### [報導：英國警方對行動人士使用手機資料擷取技術](https://zeteo.uk/p/revealed-how-uk-police-use-phone) ⭐️ 6.0/10

報導指出，英國警方正對行動人士使用手機資料擷取技術。提供的資料未說明所用工具、擷取方式或警方援引的法律依據。

hackernews · latein · 12月11日 17:16 · [社群討論](https://news.ycombinator.com/item?id=50856029)

**「法律背景」** 英國《2000 年調查權力規範法》第 49 條允許在特定條件下發出通知，要求披露加密金鑰或密碼；第 53 條規定，明知而未按通知要求披露可能構成犯罪。現有資料未顯示本案曾發出此類通知。

**「社群討論」** 一名留言者質疑警方將資源投入調查巴勒斯坦倡議人士。另一人提及英國《2000 年調查權力規範法》有關揭露加密金鑰或密碼的規定，認為當事人在手機遭擷取前可能已有法律風險。

<details><summary>參考連結</summary>
<ul>
<li>Regulation of Investigatory Powers Act 2000, Section 53</li>

</ul>
</details>

**標籤**: `#digital-privacy`, `#mobile-security`, `#surveillance`, `#uk-policing`

---

<a id="item-tech-news-9"></a>
### [OpenFace 自稱永久儲存開源 AI 模型](https://openface.co/) ⭐️ 6.0/10

OpenFace 將自己定位為開源 AI 模型的永久典藏庫，提供尋找模型的使用者另一個資源。現有資料未說明其儲存機制，也不足以驗證永久儲存的承諾。

hackernews · RachelF · 12月11日 08:57 · [社群討論](https://news.ycombinator.com/item?id=50850418)

**「背景」** 開放權重模型通常讓使用者下載、執行或微調模型引數；「開源」有時還要求公開訓練程式碼，以及足以重建模型的資料細節，兩者並不一定相同。

**「社群討論」** 有網友呼籲模型發布網站提供檔案雜湊值，方便使用者辨識原始模型與衍生或量化版本。另一名網友認為，可下載、微調及執行的「開放權重」不一定等同「開源」：後者還需要訓練程式碼與足夠的資料細節，才能重建同等模型。

**標籤**: `#AI models`, `#model archives`, `#open weights`, `#model integrity`

---

<a id="item-tech-news-10"></a>
### [護照與移民系統遭入侵報導引發討論](https://eaton-works.com/2026/12/10/god-mode-at-the-border/) ⭐️ 6.0/10

一篇文章指稱護照、簽證及移民系統遭入侵，但目前未提供文章內容，無法確認受影響的系統、入侵方式或事件範圍。

hackernews · matteason · 12月11日 08:17 · [社群討論](https://news.ycombinator.com/item?id=50850084)

**「背景」** 衣索比亞的電子簽證平臺設有管理入口，供移民官員核准或拒絕申請；申請資料包含護照與旅行資訊。

**「社群討論」** 有評論者認為，政府採購的競爭規定及偏向最低標的程式，可能限制承包商的選擇；這是其個人經驗與看法。另一名評論者主張，漏洞遲遲未修補可能讓外國攻擊者有機可乘，不應一概禁止研究人員公開漏洞。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://eaton-works.com/2026/12/10/god-mode-at-the-border/">God Mode at the Border: Compromising Global Passport , Visa , and...</a></li>

</ul>
</details>

**標籤**: `#cybersecurity`, `#government systems`, `#immigration`, `#vulnerability disclosure`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d12","frontiers":{"GitHub":"2026\u002d12\u002d11T20:31:13+00:00","Hacker News":"2026\u002d12\u002d11T20:31:13+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d11T20:31:13+00:00","RSS/Simon Willison":"2026\u002d12\u002d11T20:31:13+00:00","Telegram":"2026\u002d12\u002d11T20:31:13+00:00"},"recent":{"009ad2db95ef5b379d6f20a7189d2345ef08242464a967529a166217d1c62960":"2026\u002d12\u002d09T20:31:17+00:00","03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","06405553aff49d952dcfb402e914a825ec190a9690eb43f779c8263e448aee69":"2026\u002d12\u002d11T20:31:13+00:00","06f0b5e1656dc94646ff3f7c12c4b67371758c6592e35f92be3eb89c188c0481":"2026\u002d12\u002d08T20:31:23+00:00","0b4cd0ca1e493d4083ed8c123d0a59dd6434056877f4df96346217c3b1d288be":"2026\u002d12\u002d08T20:31:23+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","12fd2086109e247a33eaacc26e4864fdde7bc468d3fb0861e2993f0508c1175c":"2026\u002d12\u002d11T20:31:13+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1a44dc3b2306d495e3f97adc649249b7c77fd6209363ef117b60bbe63206478f":"2026\u002d12\u002d10T20:31:17+00:00","1f083e2cc50c52781a210f06eadf43d561f0704a09f25d550a3d939e8f722a98":"2026\u002d12\u002d09T20:31:17+00:00","1f14e55da45bb6b4690c0f66a3c613f176b23be4b466de02e64e18d0b1481ccc":"2026\u002d12\u002d08T20:31:23+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","247b59f210cd50026ed4f985aa23bbfe952e14c9c4c32dac3a229982a0fb557d":"2026\u002d12\u002d11T20:31:13+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","2b8a7a443944804da26cb992d054d0da048f1697d2cea7ececf51bad132bcb9e":"2026\u002d12\u002d10T20:31:17+00:00","2b9637ed6b524f438b65a47045b16f00cff324f789f2fe7154cc8b02b2aa92e7":"2026\u002d12\u002d10T20:31:17+00:00","2f717b2c3302108f8acc24d81f6e12016c58710ab69c48e9ee78733cf043e66a":"2026\u002d12\u002d11T20:31:13+00:00","2f946eca3332e1f159170e9e2960b4f969ea1b252f6b780c27537b047d9bdcf7":"2026\u002d12\u002d11T20:31:13+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","3199abdd778d20b02a7de45d429e17a1eb7944de6037f6bd2debfb6f98883230":"2026\u002d12\u002d09T20:31:17+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","31b19909b8c3fd34e90c09d3531ef188ea494638723ac863a8897199db2d10a1":"2026\u002d12\u002d11T20:31:13+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","3509e40fc6810fb9241fc86664f058bb6a9f5c6906218cbed389ddebe6210535":"2026\u002d12\u002d09T20:31:17+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3cf69ffa9cf08473186710b17aa4c0464f77835f3d5424d0319540d02ba89048":"2026\u002d12\u002d08T20:31:23+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","3e7714bb979f904143a162e4cd5b15d8ff5083cf83ed2d7a0d025c318cb3dd6d":"2026\u002d12\u002d11T20:31:13+00:00","3e9a02010f0fa3c55094ad4cf336cff1021e0188a528453a1ea12521fe81dc20":"2026\u002d12\u002d10T20:31:17+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4141288db6d876e4722e5df1d8d7c164bbb0a53b006800452b16e46bb9ff64fb":"2026\u002d12\u002d10T20:31:17+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","47259cd067e598e601d8d26bee85f0c63fb600fc3d0b2f293d1ba6a82834114f":"2026\u002d12\u002d08T20:31:23+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4936428e2a16ec2a5056976572a8d2acc73017db62a011d173cb842787426c87":"2026\u002d12\u002d11T20:31:13+00:00","49b7cda2183383fa0b4315a371b876014c01abb843808280240e3eab4e1ac8b5":"2026\u002d12\u002d10T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","4cdf46bfaf563c47678ae5af15d7e18a2ca3f98359a01c755b056e58da5bf757":"2026\u002d12\u002d10T20:31:17+00:00","5239fa515cd875e99a30e44c9b8df9f622a7c3ccac3cff10472977404334cd06":"2026\u002d12\u002d11T20:31:13+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","528f38dba0f683abbe1e66a2ec33c7ae77c33ea2d78448e9064cb9de58861b0d":"2026\u002d12\u002d11T20:31:13+00:00","52cbac0a199b29e47201f505e07f2b49f6448987bbf598a9007e330300c5789f":"2026\u002d12\u002d08T20:31:23+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","568042210e8049035790e0182a03d849c26ed9a88a52afb8042cc17e889dd3c3":"2026\u002d12\u002d10T20:31:17+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5b733ad4be815b32dd637caca9551894ccbd380b2d5ad1acb8740324d51dbad4":"2026\u002d12\u002d08T20:31:23+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cba86163183754f20a23f9537f47c91e833d99dcd3919257ec2058906cc8065":"2026\u002d12\u002d09T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","5e46c5dcef33a94ba565e8f5881e88b0cda5319f054257703d7682cb96ea39ba":"2026\u002d12\u002d08T20:31:23+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","62b0e8b1bc78e3b48f626bb6d405fc7b448edf817ff9576840443ddfd2581ecf":"2026\u002d12\u002d10T20:31:17+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","63d2f096c0a2772eb226ab630e2081c24cef8aff56abd4eb7d3cfe5c00455c7c":"2026\u002d12\u002d11T20:31:13+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6be3adf1d530231a097e58fed4f8d1e4edba40e871722a1dc05b39518773bd00":"2026\u002d12\u002d10T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","738111ebc8c098c67d3480294a075c26b44a9d8f793cae194ab97776d7f11585":"2026\u002d12\u002d09T20:31:17+00:00","7475a6cbd24d55c46a0a2601e5650cb39fb5484ee2d6505091e17fa8e5c09763":"2026\u002d12\u002d10T20:31:17+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","7946528c84187b22b57cbef5848a16b4830b7adfc726381c355ccfee4165c046":"2026\u002d12\u002d09T20:31:17+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7a1bc279da0579764ca8d0bf4a5e0721e6e9036027ad9ac8a127dec68a630e5a":"2026\u002d12\u002d10T20:31:17+00:00","7a806a3265d1ab8c698be28a6b2e8b3f056494b210a4fb967fb254ce89173c47":"2026\u002d12\u002d08T20:31:23+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8189c0b90e0159e5c5302d0a808dac966060370a2a10dafd83d4054cea027243":"2026\u002d12\u002d08T20:31:23+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","83fd3c2bb1c4eb482f73144d956cf4ea43e3aa7ce49d62370a7a67202e24a5e1":"2026\u002d12\u002d09T20:31:17+00:00","84418a7340c827b09923dcd54e7d6f819cea4cea6743e1a235fe55813035dca6":"2026\u002d12\u002d09T20:31:17+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","8799b1f76cc2005542a463d13598217b404cbb0ab6f6deec233af22630e02781":"2026\u002d12\u002d09T20:31:17+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","8e059d764e43580c8fa11d380c092c14576ee6595c960aee996388984bafb178":"2026\u002d12\u002d09T20:31:17+00:00","8f7f77581b16f5396c395deb5af807411bc651e373a51e1b04da607b8ccb623e":"2026\u002d12\u002d09T20:31:17+00:00","913e652e9ba5179be8a4048bb82cf73c03bcce9e79850353bee6fa56596760c1":"2026\u002d12\u002d10T20:31:17+00:00","92a203724af1d61cb1b692a1a6ec52ef50cb9af2d8ed25b2fb78d64f4ef02e83":"2026\u002d12\u002d11T20:31:13+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","93251a6cb55208d954aef7665523dd6e00ffc0b7abb0fc30ab34ba4c67f13c41":"2026\u002d12\u002d11T20:31:13+00:00","966960b6837ced5170b823d9623b337e2993bc30c3f50ab902da9de1cdeda1a3":"2026\u002d12\u002d10T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9a1a48159bb0d2540b43962247bcff3ef11ab65f8e35a50c0a7e2e9e1b46c898":"2026\u002d12\u002d11T20:31:13+00:00","9d572df658b6fd53ff706b281cd88aa970bc3b98ba02499a36e78a3b3d175fa1":"2026\u002d12\u002d08T20:31:23+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a235107a97b7fdc46b81e38f0f60921aa78ce2fdefb6605a3089dcd7c94f68b4":"2026\u002d12\u002d09T20:31:17+00:00","a24dc817abbced3e132bc73239c576fc55b2899b45c78a1189fc8411bf25f9ec":"2026\u002d12\u002d11T20:31:13+00:00","a4bb29b6083e706fc463c9a4e2a0830a095864fbb56bda65a76d87156227c4db":"2026\u002d12\u002d09T20:31:17+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","a6f61dcfd2d3825b627159302e139aafd187c2a707343eadad98398d63102843":"2026\u002d12\u002d08T20:31:23+00:00","a745f65275a8965d849f42065de90b06ca68b1da020b3e7077a381d4c815c95e":"2026\u002d12\u002d09T20:31:17+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b38a5f4b1cfc9fa438b3b5f2ff28531fe12a143ad5d5bad0c6a5799992d5767a":"2026\u002d12\u002d09T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b86500fa1fdc47dc4374d7768aaf9d5128ef5398259a3cfad212553fda1223d5":"2026\u002d12\u002d11T20:31:13+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","baa0797de87ff11314b5bdb613c4e51eeb38c3a7d0f6437f3a34e1fa81832d99":"2026\u002d12\u002d09T20:31:17+00:00","bad61ce862d2fdb409715dfd525df9c9b384cb87dfd2b2414a1e0d6fb26269ef":"2026\u002d12\u002d09T20:31:17+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c0248ee43daebb203ee736656eb4437df93d2db38574814bb025ef9b3b7bd3fa":"2026\u002d12\u002d08T20:31:23+00:00","c12a3e57f3bc612fa115b74065e2bcfcbef6f3773df369e6029c59fd6961a77b":"2026\u002d12\u002d10T20:31:17+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c762173472b5973ae85d243b7cb3e10d6d11887c2f886de38b432280ebc21e17":"2026\u002d12\u002d11T20:31:13+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cc3eff7f859bfee4709b7e891790222c6ebbac8715c8effc09865e74981120fa":"2026\u002d12\u002d08T20:31:23+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d0361ab7fe203c06d9947fcdb2cc20b00a0debf4b1b8c49d24d957547014c9c7":"2026\u002d12\u002d09T20:31:17+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d4f61875a7a83a32f0ed2b9984c658ef7c46042c8f24ba7099aafd2d167c3868":"2026\u002d12\u002d08T20:31:23+00:00","d6a2ae8baf0e1cf21f1cdf6b7c3709af941d9288a95789e32597f3e4a5544eea":"2026\u002d12\u002d11T20:31:13+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","da480422c2ada585563988a08b77c67bce67bf3800c126364c4d80fd86fad23f":"2026\u002d12\u002d08T20:31:23+00:00","da8d976de82e5f8e2c48286438f2cd20fcb46e094e5760103a3022d30bc3e42f":"2026\u002d12\u002d10T20:31:17+00:00","dce0dbd1148cc3a5bbd1b7449838bc670ea7621edc2f628e6d75ee80744a2f92":"2026\u002d12\u002d08T20:31:23+00:00","e12e2bee349139e98dda56ca58d80cf5b248d0e4aa3d6231515363397ba01731":"2026\u002d12\u002d11T20:31:13+00:00","e8b9ff567dac965510035a8060a2e34e5515adfc191f4295b9f89e07a626e4bf":"2026\u002d12\u002d10T20:31:17+00:00","e9795e5995fac72a5b62325eabbb8e097e620b5458025f1789aa5c2eb6647cdf":"2026\u002d12\u002d10T20:31:17+00:00","e9b8e3fb2d2b279d5797bffd8e62c0591b6c6a452fe4a4aea7074312e200a59d":"2026\u002d12\u002d11T20:31:13+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ec98185a443f0480bf02553686be0b54b08bf86e4f993a1dc8e967224ba12b73":"2026\u002d12\u002d08T20:31:23+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f5b8b1432c21d71e260a655ddfce46f89df33b17c77d9d48ac6fafc3554788a4":"2026\u002d12\u002d10T20:31:17+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00","fb598781b5d70f110d7109ff0589f7b1bf5c37188943cb6190a5a9a4ecf2b68d":"2026\u002d12\u002d08T20:31:23+00:00","fc9a902f53cf15fa64f92105463894c550c51abe782c6320589e794611fb9f9a":"2026\u002d12\u002d08T20:31:23+00:00","fcd8d5e7199a584aed19b04f1143bef86422143b911cbbbfa2de75c61c51657e":"2026\u002d12\u002d09T20:31:17+00:00","ff0dedbd63af35b2eea398807ab42331b48296fc48294f333e4bfb3d073a9147":"2026\u002d12\u002d10T20:31:17+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","previous_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d10T20:21:17+00:00","status":"empty","until":"2026\u002d12\u002d11T20:31:13+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","previous_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d10T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d11T20:31:13+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","previous_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d10T20:21:17+00:00","status":"empty","until":"2026\u002d12\u002d11T20:31:13+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d11T20:31:13+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","previous_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d10T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d11T20:31:13+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d11T20:31:13+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","previous_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d10T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d11T20:31:13+00:00"}},"until":"2026\u002d12\u002d11T20:31:13+00:00"} -->
