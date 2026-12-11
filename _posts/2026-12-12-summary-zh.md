---
layout: default
title: "Horizon Summary: 2026-12-12 (ZH)"
date: 2026-12-12
lang: zh
---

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