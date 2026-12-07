# Horizon 每日快遞 - 2026-12-08

> 從 30 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [TeamViewer 使用者端漏洞鏈可能遭網路遠端執行程式碼](#item-tech-news-1) ⭐️ 8.0/10
2. [DeepMind 開源 Formal Papers 論文形式化程式碼](#item-tech-news-2) ⭐️ 8.0/10
3. [NSA 擬限制 AI 密碼學研究，三家公司暫停相關工作](#item-tech-news-3) ⭐️ 8.0/10
4. [pnpm 路徑遍歷漏洞可覆寫 Git hooks](#item-tech-news-4) ⭐️ 8.0/10
5. [Wasmdroid 在瀏覽器分頁執行 Android 17](#item-tech-news-5) ⭐️ 7.0/10
6. [DoorDash 資料外洩通知引發使用者質疑](#item-tech-news-6) ⭐️ 7.0/10
7. [哈佛工作論文：2.9% 美國消費者付費使用生成式 AI](#item-tech-news-7) ⭐️ 7.0/10
8. [研究人員揭露 Telegram 語音訊息遠端執行漏洞](#item-tech-news-8) ⭐️ 7.0/10
9. [阿爾卑斯離網山屋的 LoRa 連線方案](#item-tech-news-9) ⭐️ 6.0/10
10. [Tesla 與 SpaceX 終止合併談判](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [TeamViewer 使用者端漏洞鏈可能遭網路遠端執行程式碼](https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/) ⭐️ 8.0/10

TeamViewer 使用者端傳出 CVSS 10.0 嚴重漏洞鏈，攻擊者可能透過網路執行程式碼。所有受支援平臺都有修正版，使用者應立即更新；目前沒有跡象顯示漏洞已遭利用。

hackernews · gaybees · 12月7日 11:35 · [社群討論](https://news.ycombinator.com/item?id=50793983)

**「背景」** TeamViewer 是讓使用者透過網路連線並遠端控制其他裝置的軟體。漏洞鏈是指攻擊者串連多個漏洞，以達成單一漏洞可能無法造成的效果；CVSS 10.0 是最高嚴重度評分，並不代表已有實際攻擊。

**「社群討論」** 有留言者引述 TeamViewer 的伺服器端防護措施：受影響版本的裝置只會接受曾成功連線的物件，更新後才能接受新物件連線。該留言也指出，這項措施不能取代安全性更新。

**標籤**: `#TeamViewer`, `#remote code execution`, `#security vulnerabilities`, `#remote access`

---

<a id="item-tech-news-2"></a>
### [DeepMind 開源 Formal Papers 論文形式化程式碼](https://github.com/google-deepmind/formal-papers) ⭐️ 8.0/10

Google DeepMind 在 GitHub 開源 Formal Papers，初始版本包含近 2.8 萬篇數學與電腦科學論文的 AI 生成 Lean 4 形式化程式碼，分佈於 43 個儲存庫，並經 Lean 4 核心檢查。其中 1,109 篇論文被標記為「關鍵結論遭證偽」，但 DeepMind 預期部分結果有誤，形式化的定理敘述可能偏離原論文。

telegram · zaihuapd · 12月7日 00:19

**「背景」** 形式化是將定理與證明轉換為可由 Lean 4 核心檢查的表述；檢查透過代表證明符合該形式化表述，但不能保證表述忠於原論文。

**「影響」** 研究人員使用這些結果時，仍需核對形式化敘述是否忠於原論文；透過 Lean 核心檢查或被標記為證偽，並不等同於原論文結論已獲可靠驗證或推翻。

**標籤**: `#Google DeepMind`, `#Lean 4`, `#形式化驗證`, `#AI 輔助數學`, `#開源`

---

<a id="item-tech-news-3"></a>
### [NSA 擬限制 AI 密碼學研究，三家公司暫停相關工作](https://www.reuters.com/world/us-nsa-weighing-restrictions-ai-powered-cryptography-work-2026-12-06/) ⭐️ 8.0/10

據路透社引述兩名知情人士，美國國家安全域性（NSA）正考慮限制 AI 公司的密碼學研究，並已要求 Google、OpenAI 和 Anthropic 暫停相關工作，三家公司均已照辦。考慮中的措施包括要求研究人員取得安全許可，以及讓 NSA 優先檢視 AI 破解密碼的重大發現。若實施安全許可要求，將是美國自 1990 年代以來最嚴格的密碼技術限制。OpenAI 和 Anthropic 則表示，放緩正當研究無法阻止對手取得類似發現。

telegram · zaihuapd · 12月7日 01:24

**「背景」** Horizon 12 月 6 日的日報曾報導，OpenAI 與 Anthropic 表示，兩家公司的研究人員在測試尚未發布的模型時，分別發現部分網際網路密碼技術中長期存在的數學弱點。兩家公司稱，這些發現不會立即威脅公眾，也不影響美國國家標準暨技術研究院（NIST）的後量子密碼標準；但當時未具體說明受影響的技術或弱點。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic/">2026-12-06 — OpenAI and Anthropic report cryptographic weaknesses</a></li>

</ul>
</details>

**標籤**: `#AI 政策`, `#密碼學`, `#國家安全`, `#AI 研究`

---

<a id="item-tech-news-4"></a>
### [pnpm 路徑遍歷漏洞可覆寫 Git hooks](https://www.rapid7.com/db/vulnerabilities/cve-2026-145650/) ⭐️ 8.0/10

Rapid7 收錄的 CVE-2026-145650 顯示，pnpm 12.0.0 起至 12.10.0 之前的版本存在路徑遍歷漏洞，CVSS 評分為 10 分。啟用 enable-global-virtual-store 時，惡意相依套件可透過特製版本字串將檔案寫入儲存目錄之外，藉由覆寫 Git hooks 執行程式碼。

telegram · zaihuapd · 12月7日 06:48

**「背景」** 路徑遍歷是指透過操縱檔案路徑，讓程式存取原本預定目錄之外的位置。Git hooks 則是在特定 Git 操作發生時執行的指令碼。

**「影響」** 使用受影響版本的開發者應檢查是否啟用 enable-global-virtual-store，並留意相依套件的來源。

**標籤**: `#pnpm`, `#path traversal`, `#software supply chain security`, `#package management`

---

<a id="item-tech-news-5"></a>
### [Wasmdroid 在瀏覽器分頁執行 Android 17](https://wasmdroid.dev/) ⭐️ 7.0/10

Wasmdroid 展示了在瀏覽器分頁中執行 Android 17，並將 Linux 編譯為 WebAssembly。現有資料未說明這項展示的實作細節或完整相容性條件。

hackernews · lucamark · 12月7日 09:06 · [社群討論](https://news.ycombinator.com/item?id=50792971)

**「技術背景」** WebAssembly 是可在瀏覽器中執行的程式碼格式。unkernel 將 Linux 核心與名為 kwemu 的 AArch64 CPU 元件一起編譯成 WebAssembly，並透過 JavaScript SDK 互動。

**「社群討論」** 一名使用者表示成功在 Android 手機的瀏覽器中執行；另一名 Pixel 10 Pro XL 使用者則遇到 GPU 尚不支援的提示。另有使用者回報下載大小為 1.2GB，並遇到免費每日使用額度已滿的訊息。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/pithings/unkernel">pithings/ unkernel : A real Linux kernel , compiled to WebAssembly .</a></li>

</ul>
</details>

**標籤**: `#Android`, `#WebAssembly`, `#Linux`, `#Browser Computing`

---

<a id="item-tech-news-6"></a>
### [DoorDash 資料外洩通知引發使用者質疑](https://news.ycombinator.com/item?id=50795410) ⭐️ 7.0/10

Hacker News 上有使用者質疑 DoorDash 是否已直接通知所有受資料外洩影響的人；該討論稱事件涉及 2.74 億個帳號。發文者表示，自己是從 Have I Been Pwned 得知個資在 2026 年 10 月的 DoorDash 事件中外洩，涉及姓名、電子郵件、電話號碼及實體地址。據發文者引述，DoorDash 表示已停止未經授權的存取，並「依照要求直接通知受影響使用者」，但發文者在郵件紀錄中找不到通知。

hackernews · jamesdwilson · 12月7日 14:06

**「背景」** Have I Been Pwned（HIBP）是資料外洩通報服務，可提醒使用者其資料是否出現在外洩紀錄中。HIBP 指出，DoorDash 於 2026 年 11 月發現攻擊，研判入侵始於 10 月；自稱「The Cabal」的團體宣稱涉案，並發布了 690 萬筆消費者資料樣本。

**「社群討論」** 部分留言者也表示只收到 Have I Been Pwned 的警示，未收到 DoorDash 通知；另有留言者表示曾在 12 月 3 日收到 DoorDash 的通知郵件，也有餐廳業者表示收到了合作夥伴通知。這些個別經驗無法確認 DoorDash 的整體通知範圍或是否符合相關規定。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://haveibeenpwned.com/Breach/DoorDash2026">DoorDash (2026) Data Breach - Have I Been Pwned</a></li>

</ul>
</details>

**標籤**: `#data breaches`, `#privacy`, `#DoorDash`, `#breach notification`

---

<a id="item-tech-news-7"></a>
### [哈佛工作論文：2.9% 美國消費者付費使用生成式 AI](https://fortune.com/2026/12/06/ai-subscription-retention-harvard-study/) ⭐️ 7.0/10

哈佛商學院教授 Mark Egan 牽頭的工作論文估計，截至 2026 年 4 月，約 2.9% 的美國消費者為至少一項主流生成式 AI 服務付費；OpenAI、Anthropic、Google 和 xAI 的年留存率介於 20% 至 45%。研究分析了 1.74 億名消費者、1,140 億筆銀行卡交易。作者估計，價格上漲 10% 會使需求下降 46%，且幾乎所有付費使用者都選擇月費不超過 30 美元的基本方案；來源未說明這些估計的具體方法與限制。

telegram · zaihuapd · 12月7日 09:28

**「研究背景」** 這項研究以信用卡與金融卡交易資料衡量付費服務的採用情況，因此付費比例不等同於包含免費使用者在內的整體生成式 AI 使用率。

**「可能影響」** 這項價格敏感度估計顯示，生成式 AI 服務若調漲訂閱價格，可能面臨付費需求下降的風險；但實際影響仍取決於研究方法及各服務的定價條件。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.nber.org/papers/w35953">Competition in Generative AI: Evidence from Consumer Demand</a></li>

</ul>
</details>

**標籤**: `#生成式 AI`, `#AI 訂閱`, `#使用者留存`, `#價格敏感度`

---

<a id="item-tech-news-8"></a>
### [研究人員揭露 Telegram 語音訊息遠端執行漏洞](https://x.com/k_firsov/status/2129867812432732298) ⭐️ 7.0/10

研究人員稱，Telegram 存在遠端程式碼執行漏洞，使用者播放特製語音訊息時可能執行惡意程式碼；他們在 macOS 版展示了播放後啟動計算機的效果。研究人員表示漏洞影響 iOS、Android 和桌面版，Telegram 安全團隊已確認發布修補程式。Telegram 創辦人杜洛夫則稱，漏洞源自 FFmpeg，已於今年夏天在 FFmpeg 8.1.2 修復，Telegram 的 iOS 和 Android 版數個月前已改用該版本。具體漏洞成因、受影響的 Telegram 版本範圍及 CVE 編號尚未公開。

telegram · zaihuapd · 12月7日 11:11

**「背景」** FFmpeg 是用於處理音訊與影片的開源多媒體軟體。Telegram 創辦人杜羅夫表示，此漏洞源自 FFmpeg，並已在其 8.1.2 版修復；Telegram 的 iOS 和 Android 版數月前已採用該版本。

**「使用者應留意」** 使用者可將 Telegram 更新至最新版本；不過，現有說法未明確列出各桌面平臺的修復版本。

**標籤**: `#Telegram`, `#遠端程式碼執行`, `#安全漏洞`, `#FFmpeg`

---

<a id="item-tech-news-9"></a>
### [阿爾卑斯離網山屋的 LoRa 連線方案](https://www.jakobmaier.at/posts/off-grid-lora-in-the-alps/) ⭐️ 6.0/10

一篇文章探討如何利用 LoRa 為阿爾卑斯山上的離網山屋提供連線。由於未提供文章內文，無法確認其具體架構、是否已實作或連線效果。

hackernews · quintussss · 12月7日 10:46 · [社群討論](https://news.ycombinator.com/item?id=50793627)

**「背景」** LoRa 是一種低功耗無線電技術，可跨越數公里傳送少量資料，適合感測器等低資料量應用。

**「社群討論」** 一位使用者表示，在倫敦市中心使用兩個 LoRa 模組時，若沒有清楚的視線路徑，連線便不可靠，而且速度較適合傳送文字。另一位網友建議，若距離和視線條件合適，可考慮使用 AirFiber 等無線鏈路提供完整網際網路連線。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.adafruit.com/2026/12/07/no-internet-no-problem-lora-for-an-off-grid-alpine-hut/">No internet, no problem: LoRa for an off-grid Alpine hut</a></li>

</ul>
</details>

**標籤**: `#LoRa`, `#off-grid networking`, `#wireless communications`, `#LoRaWAN`

---

<a id="item-tech-news-10"></a>
### [Tesla 與 SpaceX 終止合併談判](https://www.ft.com/content/28e30186-b30d-43b6-bb07-c03611ba39b2) ⭐️ 6.0/10

據報導，Tesla 在 12 月 7 日提交美國證券交易委員會的 8-K 檔案中表示，已終止與 SpaceX 的潛在業務合併談判。兩家公司先前各自成立特別委員會協商交易條款，但未能就估值等事項達成一致。Tesla 為此成立的特別委員會已解散，所聘顧問也已停止服務。

hackernews · ViktorRay · 12月7日 12:12 · [社群討論](https://news.ycombinator.com/item?id=50794287)

**「背景」** Horizon 11 月 26 日的日報曾報導，兩家公司據稱計畫協商一項約 3.5 兆美元的全股票合併案，但當時尚未接近達成協議。特別委員會需要協商換股比例，並爭取股東支援；如今談判已終止。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://thenextweb.com/news/spacex-tesla-merger-five-directors-special-committees">2026-11-26 — SpaceX and Tesla Reportedly Discuss $3.5 Trillion Stock Merger</a></li>

</ul>
</details>

**標籤**: `#Tesla`, `#SpaceX`, `#mergers and acquisitions`, `#technology industry`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d08","frontiers":{"GitHub":"2026\u002d12\u002d06T20:31:18+00:00","Hacker News":"2026\u002d12\u002d07T20:31:26+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d07T20:31:26+00:00","RSS/Simon Willison":"2026\u002d12\u002d07T20:31:26+00:00","Telegram":"2026\u002d12\u002d07T20:31:26+00:00"},"recent":{"03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"failure","until":"2026\u002d12\u002d07T20:31:26+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"success","until":"2026\u002d12\u002d07T20:31:26+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"empty","until":"2026\u002d12\u002d07T20:31:26+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d07T20:31:26+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"success","until":"2026\u002d12\u002d07T20:31:26+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d07T20:31:26+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"success","until":"2026\u002d12\u002d07T20:31:26+00:00"}},"until":"2026\u002d12\u002d07T20:31:26+00:00"} -->
