# Horizon 每日快遞 - 2026-12-13

> 從 25 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [GPT-6.3 Astra 提升使用額度並支援長時間推理](#item-tech-news-1) ⭐️ 8.0/10
2. [研究人員稱聯發科 mt\_wifi 漏洞可繞過 Wi-Fi 認證](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenAI 託管的預印本探討 abc 猜想](#item-tech-news-3) ⭐️ 7.0/10
4. [Cosmopolitan v5.0 支援執行內嵌 ZIP 中的程式](#item-tech-news-4) ⭐️ 7.0/10
5. [研究人員公開 iOS 沙箱逃逸漏洞 Hotd0g](#item-tech-news-5) ⭐️ 7.0/10
6. [傳 OpenAI 規劃 2027 年上半年上市](#item-tech-news-6) ⭐️ 7.0/10
7. [華為預估全年營收破兆元，昇騰出貨逾百萬](#item-tech-news-7) ⭐️ 7.0/10
8. [SECOM 證書序號隨機性不足，約 101 萬張受影響](#item-tech-news-8) ⭐️ 7.0/10
9. [辨識科學論文中未揭露的隨機數生成](#item-tech-news-9) ⭐️ 6.0/10
10. [TRACE Act 筆記引發開放模型存取討論](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [GPT-6.3 Astra 提升使用額度並支援長時間推理](https://simonwillison.net/2026/Dec/11/gpt-63-astra/) ⭐️ 8.0/10

OpenAI 推出 GPT-6.3 Astra，表示 ChatGPT Plus、Pro 和 Business 使用者的使用額度將達 GPT-6.2 Astra 的 3 倍，API 標準與快速模式的服務速度則提高 25%。OpenAI 自報的 Terminal-Bench 4.1 結果顯示，GPT-6.3 Astra 的分數高於 Gemini 4 Neon 和 Claude Fable 5.2，每項任務成本為 Fable 的十分之一。Artificial Analysis 的評測則讓 Fable 5.2 Max 領先 Astra Max 1 分，但指出前者每項任務多使用約 23 萬個輸出 token。

rss · Simon Willison · 12月11日 22:30

**「背景」** Horizon 11 月 18 日的日報曾報導，OpenAI 推出適合高難度專案的 GPT-6.2 Astra，以及供日常工作使用的 GPT-6.2 Sol；GPT-6.3 Astra 是前者的後繼版本。Terminal-Bench 4.1 是評估模型完成命令列介面任務能力的基準測試。

**「開發者影響」** 開發者可透過 Responses API 直接傳送音訊，並使用工具分析影片；影片須先上傳至 OpenAI，或由使用者端執行工具，回傳所要求的畫格與音訊。API 也提供實驗性的持續推理模式，可讓模型跨多次工具呼叫朝目標工作，並將截止時間設為最長 24 小時。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-astra-sol/">2026-11-18 — OpenAI introduces GPT-6.2 Astra and Sol</a></li>
<li><a href="https://www.testingcatalog.com/openai-launches-gpt-6-3-astra-with-persistent-mode/">OpenAI launches GPT - 6 . 3 Astra with Persistent mode</a></li>

</ul>
</details>

**標籤**: `#GPT-6.3 Astra`, `#OpenAI`, `#AI benchmarks`, `#model costs`

---

<a id="item-tech-news-2"></a>
### [研究人員稱聯發科 mt\_wifi 漏洞可繞過 Wi-Fi 認證](https://www.openwall.com/lists/oss-security/2026/12/12/5) ⭐️ 8.0/10

安全研究人員 Mohammed al-Ramadany 表示，他在 GL.iNet GL-MT6000 路由器上測試發現，可利用聯發科 mt\_wifi 驅動程式漏洞，無須密碼接入受影響裝置的 WPA2 或 WPA3 網路。他還稱，攻擊者可恢復 WPA3 工作階段金鑰，或在認證前觸發路由器重新啟動。研究人員表示，他檢查過的韌體都未修復上述漏洞，但受影響裝置的完整範圍尚不明確。

telegram · zaihuapd · 12月12日 15:44

**「背景」** WPA2 和 WPA3 是用於保護 Wi-Fi 網路的安全協定，會透過認證限制裝置接入。此次研究指向聯發科 mt\_wifi 驅動程式的問題，並非證明 WPA2 或 WPA3 協定本身遭破解。

<details><summary>參考連結</summary>
<ul>
<li>oss-security - MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more</li>

</ul>
</details>

**標籤**: `#網路安全`, `#Wi-Fi`, `#聯發科`, `#認證繞過`

---

<a id="item-tech-news-3"></a>
### [OpenAI 託管的預印本探討 abc 猜想](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf) ⭐️ 7.0/10

OpenAI 的 GitHub 儲存庫收錄了一篇題為《The abc conjecture》的預印本。由於未提供論文內容，目前無法確認其具體主張、證明內容或獨立驗證情況。

hackernews · asdfologist · 12月12日 18:11 · [社群討論](https://news.ycombinator.com/item?id=50867875)

**「背景」** abc 猜想指出，對任意 ε &gt; 0，若互質正整數 a、b、c 滿足 a + b = c，則 c 與 rad\(abc\) 的 1 + ε 次方之比有一個僅取決於 ε 的上界。其中 rad\(abc\) 是 abc 的相異質因數之積。

**「社群討論」** 一名留言者表示，完整的 Lean 證明約有 10 萬行，其中 ABC 部分約 2.7 萬行、Transcendence 部分約 7 萬行，且不含 mathlib；這些數字及證明狀態尚未在所提供資料中得到驗證。另有留言引用數論與張量歐幾裡得幾何之間的關聯，作為討論焦點。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/README.md">math/preprints/The-abc-conjecture-December-11-2026 ... - GitHub</a></li>

</ul>
</details>

**標籤**: `#abc-conjecture`, `#formal-verification`, `#lean`, `#number-theory`

---

<a id="item-tech-news-4"></a>
### [Cosmopolitan v5.0 支援執行內嵌 ZIP 中的程式](https://github.com/jart/cosmopolitan/releases/tag/5.0.0) ⭐️ 7.0/10

跨平臺 C 標準函式庫 Cosmopolitan Libc 推出 v5.0。一名貢獻者表示，這個版本可執行內嵌 ZIP 檔案系統中的二進位程式，讓主程式及其依賴的工具能打包成單一執行檔。在 Linux 上，該功能使用 memfd，無須先將檔案解壓至磁碟。

hackernews · rowbin · 12月11日 23:10 · [社群討論](https://news.ycombinator.com/item?id=50860580)

**「背景」** Cosmopolitan Libc 是一套主打「編譯一次、跨平臺執行」的 C 函式庫。它搭配 GCC 或 Clang 產生可在 Linux、macOS、Windows 及多種 BSD 系統上原生執行的程式，無須直譯器或虛擬機器。

**「社群討論」** 一名開發者分享，ClickHouse 的完全靜態建置目前使用經修改的 Musl；依其經驗，這需要替換記憶體與字串函式及配置器，並修補 DNS 解析等問題。他們也曾考慮採用 Cosmopolitan Libc 的字串函式。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/jart/cosmopolitan/releases">Releases · jart/cosmopolitan · GitHub</a></li>

</ul>
</details>

**標籤**: `#Cosmopolitan Libc`, `#portable binaries`, `#static linking`, `#systems programming`

---

<a id="item-tech-news-5"></a>
### [研究人員公開 iOS 沙箱逃逸漏洞 Hotd0g](https://github.com/lostfnm/hotd0g) ⭐️ 7.0/10

安全研究人員 lostfnm 在 GitHub 公開名為 Hotd0g 的 iOS 沙箱逃逸漏洞，稱應用程式可藉此越權讀寫其他應用程式的部分資料。研究人員表示，漏洞影響 iOS 15.0 至 27.3 RC 候選發布版，已於 2026 年 7 月 24 日向蘋果通報，但公開時仍未修復；受影響版本與修復狀態尚未獲獨立驗證。

telegram · zaihuapd · 12月12日 01:13

**「背景」** iOS 的應用程式沙箱會隔離各 App 的資料，限制其他 App 任意存取；沙箱逃逸則是指程式突破這類存取限制。

**「使用者影響」** 若研究人員所述成立，惡意應用程式可能危及其他應用程式的部分資料。使用者應謹慎安裝應用程式，並留意 Apple 後續的修補資訊；研究人員稱公開時漏洞尚未修復。

**標籤**: `#iOS`, `#沙箱逃逸`, `#安全漏洞`, `#移動安全`

---

<a id="item-tech-news-6"></a>
### [傳 OpenAI 規劃 2027 年上半年上市](https://www.businessinsider.com/openai-to-aim-for-a-first-half-of-2027-2026-12) ⭐️ 7.0/10

據 Business Insider 報導，OpenAI 正向 IPO 業界人士表示，公司正推進 2027 年上半年上市的計畫；一名近期與管理層討論過時程的人士稱，公司的內部目標是盡快準備就緒，爭取年初上市。財務長 Sarah Friar 與總裁 Greg Brockman 此前曾公開表示，OpenAI 較可能在 2027 年內上市。報導並稱，上市估值需超過公司近期融資時的 1.25 兆美元；具體時程尚未確定。

telegram · zaihuapd · 12月12日 02:49

**「背景」** Horizon 12 月 6 日的日報曾引述報導指出，OpenAI 總裁 Greg Brockman 要求員工在傳聞中的 2027 年 IPO 前，優先提升短期營收，而非擴大使用者規模。當時的報導尚未將上市時間具體指向上半年。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://news.bloomberglaw.com/antitrust/openai-tells-staff-to-target-revenue-as-north-star-before-ipo">2026-12-06 — OpenAI Reportedly Shifts Focus From Users to Revenue</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#IPO`, `#AI industry`, `#finance`

---

<a id="item-tech-news-7"></a>
### [華為預估全年營收破兆元，昇騰出貨逾百萬](https://finance.sina.com.cn/jjxw/2026-12-12/doc-inkcvtym2991128.shtml) ⭐️ 7.0/10

華為輪值董事長徐直軍表示，華為 2026 年營收有望首次突破人民幣 1 兆元，且昇騰當年出貨量已超過 100 萬，但報導未說明出貨量的計算單位。他預估昇騰未來 5 年有望成長 10 倍，晶片將接近每年更新一代、每代算力翻倍；這些均為預測，報導未提供技術細節。

telegram · zaihuapd · 12月12日 06:17

**「背景」** 華為公佈的 2025 年全年營收為人民幣 8,809 億元。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.huawei.com/en/news/2026/3/annual-report-2025">Huawei Releases 2025 Annual Report: Performance in Line with ...</a></li>

</ul>
</details>

**標籤**: `#Huawei`, `#Ascend`, `#AI hardware`, `#semiconductor industry`

---

<a id="item-tech-news-8"></a>
### [SECOM 證書序號隨機性不足，約 101 萬張受影響](https://bugzilla.mozilla.org/show_bug.cgi?id=2096366) ⭐️ 7.0/10

日本憑證機構 SECOM Trust Systems 的部分簽發環境使用啟動時間作為亂數種子，導致約 101 萬張憑證的序號隨機性不足，且可能被重現。SECOM 已於 11 月 5 日更換產生器並移除時間種子，此後簽發的憑證不受影響。截至 11 月 30 日，仍有 143,179 張受影響憑證有效；目前資料未提供實際攻擊或利用的證據。

telegram · zaihuapd · 12月12日 13:39

**「背景」** 憑證序號用來區分同一憑證機構簽發的不同憑證。業界對 TLS 憑證的基準要求序號使用密碼學安全偽隨機數產生器的輸出。

<details><summary>參考連結</summary>
<ul>
<li>2096366 - SECOM: Predictable subscriber certificate serial numbers due to time-dependent seeding of SHA1PRNG</li>

</ul>
</details>

**標籤**: `#證書頒發機構`, `#PKI`, `#隨機數生成`, `#網路安全`

---

<a id="item-tech-news-9"></a>
### [辨識科學論文中未揭露的隨機數生成](https://moreisdifferent.blog/p/detecting-random-number-generator) ⭐️ 6.0/10

一篇文章討論如何辨識科學論文中未揭露的隨機數生成，涉及研究資料的透明度與可重現性。現有資料未說明偵測方法或其可靠度，也無法確認所討論的個案是否涉及造假。

hackernews · RachelF · 12月11日 21:40 · [社群討論](https://news.ycombinator.com/item?id=50859662)

**「背景」** 科學研究可以使用隨機數產生器建立合成資料，以測試方法的表現。這與將虛構資料冒充真實觀測值不同；判斷時需要確認資料來源是否如實揭露。

**「社群討論」** 有讀者指出，隨機數也可合法用於產生合成資料、測試方法，因此應區分合成資料與冒充真實觀測的資料。另有讀者主張期刊和研討會應要求公開產生圖表所用的程式碼與資料。

**標籤**: `#research-integrity`, `#scientific-computing`, `#random-number-generation`, `#reproducibility`

---

<a id="item-tech-news-10"></a>
### [TRACE Act 筆記引發開放模型存取討論](https://neilmacintyre.com/posts/trace-act/) ⭐️ 6.0/10

一篇關於 TRACE Act 的筆記引發討論，焦點包括法案可能如何影響開放模型的託管與下載。由於未提供文章內容或法案條文，目前無法核實法案的適用範圍及實際影響。

hackernews · neil\_macintyre · 12月12日 05:16 · [社群討論](https://news.ycombinator.com/item?id=50862859)

**「法案背景」** Horizon 12 月 11 日的日報曾報導，美國兩黨議員提出 TRACE Act，擬要求託管平臺查核特定 AI 模型和工具上傳者及下載者的身分。這次文章則討論該提案對開放模型託管和取得的潛在影響。

**「潛在影響」** 若法案透過，使用者在受規範的平臺上傳或下載外國對手開發的強大 AI 模型時，可能需要接受身分驗證，無法再完全匿名取得這些模型。

**「社群討論」** 有評論者認為，即使法案不直接授權封鎖下載，託管平臺仍可能因紀錄儲存與通報要求而自行限制下載；這是該評論者對條文的解讀，尚無法核實。另一位評論者則表示，Hugging Face 的創辦人與員工反對這類針對開放原始碼的監管。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools">2026-12-11 — TRACE Act Proposes Identity Checks for Some AI Model Transfers</a></li>
<li><a href="https://www.semafor.com/article/12/09/2026/bipartisan-duo-wants-to-trace-ai-model-use">Bipartisan duo wants to trace AI model use | Semafor</a></li>

</ul>
</details>

**標籤**: `#AI regulation`, `#open-source AI`, `#model hosting`, `#technology policy`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d13","frontiers":{"GitHub":"2026\u002d12\u002d12T20:31:14+00:00","Hacker News":"2026\u002d12\u002d12T20:31:14+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d12T20:31:14+00:00","RSS/Simon Willison":"2026\u002d12\u002d12T20:31:14+00:00","Telegram":"2026\u002d12\u002d12T20:31:14+00:00"},"recent":{"009ad2db95ef5b379d6f20a7189d2345ef08242464a967529a166217d1c62960":"2026\u002d12\u002d09T20:31:17+00:00","03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","06405553aff49d952dcfb402e914a825ec190a9690eb43f779c8263e448aee69":"2026\u002d12\u002d11T20:31:13+00:00","06f0b5e1656dc94646ff3f7c12c4b67371758c6592e35f92be3eb89c188c0481":"2026\u002d12\u002d08T20:31:23+00:00","0b4cd0ca1e493d4083ed8c123d0a59dd6434056877f4df96346217c3b1d288be":"2026\u002d12\u002d08T20:31:23+00:00","0d082e5714093d2eeb7752afcc9f07fe57fcbf3efd0a342a30dd9bc1f610dd8f":"2026\u002d12\u002d12T20:31:14+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","12fd2086109e247a33eaacc26e4864fdde7bc468d3fb0861e2993f0508c1175c":"2026\u002d12\u002d11T20:31:13+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1a44dc3b2306d495e3f97adc649249b7c77fd6209363ef117b60bbe63206478f":"2026\u002d12\u002d10T20:31:17+00:00","1da20b4923effb652e20ec468c23f8bc0370bd83967eb51d1650d45c90b1435c":"2026\u002d12\u002d12T20:31:14+00:00","1f083e2cc50c52781a210f06eadf43d561f0704a09f25d550a3d939e8f722a98":"2026\u002d12\u002d09T20:31:17+00:00","1f14e55da45bb6b4690c0f66a3c613f176b23be4b466de02e64e18d0b1481ccc":"2026\u002d12\u002d08T20:31:23+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","247b59f210cd50026ed4f985aa23bbfe952e14c9c4c32dac3a229982a0fb557d":"2026\u002d12\u002d11T20:31:13+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","2b8a7a443944804da26cb992d054d0da048f1697d2cea7ececf51bad132bcb9e":"2026\u002d12\u002d10T20:31:17+00:00","2b9637ed6b524f438b65a47045b16f00cff324f789f2fe7154cc8b02b2aa92e7":"2026\u002d12\u002d10T20:31:17+00:00","2f717b2c3302108f8acc24d81f6e12016c58710ab69c48e9ee78733cf043e66a":"2026\u002d12\u002d11T20:31:13+00:00","2f946eca3332e1f159170e9e2960b4f969ea1b252f6b780c27537b047d9bdcf7":"2026\u002d12\u002d11T20:31:13+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","3199abdd778d20b02a7de45d429e17a1eb7944de6037f6bd2debfb6f98883230":"2026\u002d12\u002d09T20:31:17+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","31b19909b8c3fd34e90c09d3531ef188ea494638723ac863a8897199db2d10a1":"2026\u002d12\u002d11T20:31:13+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","3509e40fc6810fb9241fc86664f058bb6a9f5c6906218cbed389ddebe6210535":"2026\u002d12\u002d09T20:31:17+00:00","35d117906b7aedc17e3dcb0319ffb45a3938ec138b78487d5c8da020111deb16":"2026\u002d12\u002d12T20:31:14+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3cf69ffa9cf08473186710b17aa4c0464f77835f3d5424d0319540d02ba89048":"2026\u002d12\u002d08T20:31:23+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","3e7714bb979f904143a162e4cd5b15d8ff5083cf83ed2d7a0d025c318cb3dd6d":"2026\u002d12\u002d11T20:31:13+00:00","3e9a02010f0fa3c55094ad4cf336cff1021e0188a528453a1ea12521fe81dc20":"2026\u002d12\u002d10T20:31:17+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4141288db6d876e4722e5df1d8d7c164bbb0a53b006800452b16e46bb9ff64fb":"2026\u002d12\u002d10T20:31:17+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","4697f91819743a1e30031cc34c46f36bd7f7b33d92b4fc93f8e9da066c263c8d":"2026\u002d12\u002d12T20:31:14+00:00","47259cd067e598e601d8d26bee85f0c63fb600fc3d0b2f293d1ba6a82834114f":"2026\u002d12\u002d08T20:31:23+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4936428e2a16ec2a5056976572a8d2acc73017db62a011d173cb842787426c87":"2026\u002d12\u002d11T20:31:13+00:00","49b7cda2183383fa0b4315a371b876014c01abb843808280240e3eab4e1ac8b5":"2026\u002d12\u002d10T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","4c01d26236cf3b91c1c4e08b989d750be29ee9a950c32ab9e3e6cca48ab688a9":"2026\u002d12\u002d12T20:31:14+00:00","4cdf46bfaf563c47678ae5af15d7e18a2ca3f98359a01c755b056e58da5bf757":"2026\u002d12\u002d10T20:31:17+00:00","5239fa515cd875e99a30e44c9b8df9f622a7c3ccac3cff10472977404334cd06":"2026\u002d12\u002d11T20:31:13+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","528f38dba0f683abbe1e66a2ec33c7ae77c33ea2d78448e9064cb9de58861b0d":"2026\u002d12\u002d11T20:31:13+00:00","52cbac0a199b29e47201f505e07f2b49f6448987bbf598a9007e330300c5789f":"2026\u002d12\u002d08T20:31:23+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","568042210e8049035790e0182a03d849c26ed9a88a52afb8042cc17e889dd3c3":"2026\u002d12\u002d10T20:31:17+00:00","5693cd1ec0820dcb526f81bef5ec88b4c7c9b8daf010031d75c33168798f0ac7":"2026\u002d12\u002d12T20:31:14+00:00","580074660290a519988128d4ca703665bed49873d8f46dd7c867284d6f629ab2":"2026\u002d12\u002d12T20:31:14+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","59ae71dbf051c55755c16b6807eb2fae537b17ba2fc4db1c4f626468b5e067da":"2026\u002d12\u002d12T20:31:14+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5b733ad4be815b32dd637caca9551894ccbd380b2d5ad1acb8740324d51dbad4":"2026\u002d12\u002d08T20:31:23+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cba86163183754f20a23f9537f47c91e833d99dcd3919257ec2058906cc8065":"2026\u002d12\u002d09T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","5e46c5dcef33a94ba565e8f5881e88b0cda5319f054257703d7682cb96ea39ba":"2026\u002d12\u002d08T20:31:23+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","62b0e8b1bc78e3b48f626bb6d405fc7b448edf817ff9576840443ddfd2581ecf":"2026\u002d12\u002d10T20:31:17+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","63d2f096c0a2772eb226ab630e2081c24cef8aff56abd4eb7d3cfe5c00455c7c":"2026\u002d12\u002d11T20:31:13+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6be3adf1d530231a097e58fed4f8d1e4edba40e871722a1dc05b39518773bd00":"2026\u002d12\u002d10T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","738111ebc8c098c67d3480294a075c26b44a9d8f793cae194ab97776d7f11585":"2026\u002d12\u002d09T20:31:17+00:00","7475a6cbd24d55c46a0a2601e5650cb39fb5484ee2d6505091e17fa8e5c09763":"2026\u002d12\u002d10T20:31:17+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","7946528c84187b22b57cbef5848a16b4830b7adfc726381c355ccfee4165c046":"2026\u002d12\u002d09T20:31:17+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7a1bc279da0579764ca8d0bf4a5e0721e6e9036027ad9ac8a127dec68a630e5a":"2026\u002d12\u002d10T20:31:17+00:00","7a806a3265d1ab8c698be28a6b2e8b3f056494b210a4fb967fb254ce89173c47":"2026\u002d12\u002d08T20:31:23+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","80d38045cc5e8f9e30ab66ba8070afab1e331224b5647ec8af193a707b02edf2":"2026\u002d12\u002d12T20:31:14+00:00","8189c0b90e0159e5c5302d0a808dac966060370a2a10dafd83d4054cea027243":"2026\u002d12\u002d08T20:31:23+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","83fd3c2bb1c4eb482f73144d956cf4ea43e3aa7ce49d62370a7a67202e24a5e1":"2026\u002d12\u002d09T20:31:17+00:00","84418a7340c827b09923dcd54e7d6f819cea4cea6743e1a235fe55813035dca6":"2026\u002d12\u002d09T20:31:17+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","8799b1f76cc2005542a463d13598217b404cbb0ab6f6deec233af22630e02781":"2026\u002d12\u002d09T20:31:17+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","8e059d764e43580c8fa11d380c092c14576ee6595c960aee996388984bafb178":"2026\u002d12\u002d09T20:31:17+00:00","8e58475fe80d3a444a364e4a43e4cbba5ce1c030e8f1fc96ca16a3ee4043da2e":"2026\u002d12\u002d12T20:31:14+00:00","8f7f77581b16f5396c395deb5af807411bc651e373a51e1b04da607b8ccb623e":"2026\u002d12\u002d09T20:31:17+00:00","90003c88a6a834bdd37db6b605baab9d72d77f81ec6880f3237efede75f0a990":"2026\u002d12\u002d12T20:31:14+00:00","913e652e9ba5179be8a4048bb82cf73c03bcce9e79850353bee6fa56596760c1":"2026\u002d12\u002d10T20:31:17+00:00","92a203724af1d61cb1b692a1a6ec52ef50cb9af2d8ed25b2fb78d64f4ef02e83":"2026\u002d12\u002d11T20:31:13+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","93251a6cb55208d954aef7665523dd6e00ffc0b7abb0fc30ab34ba4c67f13c41":"2026\u002d12\u002d11T20:31:13+00:00","966960b6837ced5170b823d9623b337e2993bc30c3f50ab902da9de1cdeda1a3":"2026\u002d12\u002d10T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9a1a48159bb0d2540b43962247bcff3ef11ab65f8e35a50c0a7e2e9e1b46c898":"2026\u002d12\u002d11T20:31:13+00:00","9d572df658b6fd53ff706b281cd88aa970bc3b98ba02499a36e78a3b3d175fa1":"2026\u002d12\u002d08T20:31:23+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a235107a97b7fdc46b81e38f0f60921aa78ce2fdefb6605a3089dcd7c94f68b4":"2026\u002d12\u002d09T20:31:17+00:00","a24dc817abbced3e132bc73239c576fc55b2899b45c78a1189fc8411bf25f9ec":"2026\u002d12\u002d11T20:31:13+00:00","a4bb29b6083e706fc463c9a4e2a0830a095864fbb56bda65a76d87156227c4db":"2026\u002d12\u002d09T20:31:17+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","a6f61dcfd2d3825b627159302e139aafd187c2a707343eadad98398d63102843":"2026\u002d12\u002d08T20:31:23+00:00","a745f65275a8965d849f42065de90b06ca68b1da020b3e7077a381d4c815c95e":"2026\u002d12\u002d09T20:31:17+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","abe6c35bd9a291f07ae93265af8f4b0afe84ec5ddbb648ae885cb5ab989c20ea":"2026\u002d12\u002d12T20:31:14+00:00","ac694a51e139781c27f399a192016ac650efa56953ca5acf027da5cd67755501":"2026\u002d12\u002d12T20:31:14+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b2e5f274d154adbad5e33359792d6a5fe2df53eec8024db28caab49fa40f5e10":"2026\u002d12\u002d12T20:31:14+00:00","b38a5f4b1cfc9fa438b3b5f2ff28531fe12a143ad5d5bad0c6a5799992d5767a":"2026\u002d12\u002d09T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b86500fa1fdc47dc4374d7768aaf9d5128ef5398259a3cfad212553fda1223d5":"2026\u002d12\u002d11T20:31:13+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","baa0797de87ff11314b5bdb613c4e51eeb38c3a7d0f6437f3a34e1fa81832d99":"2026\u002d12\u002d09T20:31:17+00:00","bad61ce862d2fdb409715dfd525df9c9b384cb87dfd2b2414a1e0d6fb26269ef":"2026\u002d12\u002d09T20:31:17+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c0248ee43daebb203ee736656eb4437df93d2db38574814bb025ef9b3b7bd3fa":"2026\u002d12\u002d08T20:31:23+00:00","c12a3e57f3bc612fa115b74065e2bcfcbef6f3773df369e6029c59fd6961a77b":"2026\u002d12\u002d10T20:31:17+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c762173472b5973ae85d243b7cb3e10d6d11887c2f886de38b432280ebc21e17":"2026\u002d12\u002d11T20:31:13+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","caf5649ed76b9b09b3d26eb4a7e422cce8adb6752527f41f1f94655f281e77a3":"2026\u002d12\u002d12T20:31:14+00:00","cc3eff7f859bfee4709b7e891790222c6ebbac8715c8effc09865e74981120fa":"2026\u002d12\u002d08T20:31:23+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d0361ab7fe203c06d9947fcdb2cc20b00a0debf4b1b8c49d24d957547014c9c7":"2026\u002d12\u002d09T20:31:17+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d3866e44b68327f12d0cfa5885fccc3442a2a3339b9d761105b6fdd0761b99a2":"2026\u002d12\u002d12T20:31:14+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d4f61875a7a83a32f0ed2b9984c658ef7c46042c8f24ba7099aafd2d167c3868":"2026\u002d12\u002d08T20:31:23+00:00","d6a2ae8baf0e1cf21f1cdf6b7c3709af941d9288a95789e32597f3e4a5544eea":"2026\u002d12\u002d11T20:31:13+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","da480422c2ada585563988a08b77c67bce67bf3800c126364c4d80fd86fad23f":"2026\u002d12\u002d08T20:31:23+00:00","da8d976de82e5f8e2c48286438f2cd20fcb46e094e5760103a3022d30bc3e42f":"2026\u002d12\u002d10T20:31:17+00:00","dce0dbd1148cc3a5bbd1b7449838bc670ea7621edc2f628e6d75ee80744a2f92":"2026\u002d12\u002d08T20:31:23+00:00","e12e2bee349139e98dda56ca58d80cf5b248d0e4aa3d6231515363397ba01731":"2026\u002d12\u002d11T20:31:13+00:00","e54d5db91b400c7038fcec815c2273e9fa9bc0d491a545f573905a1cb353bf63":"2026\u002d12\u002d12T20:31:14+00:00","e8b9ff567dac965510035a8060a2e34e5515adfc191f4295b9f89e07a626e4bf":"2026\u002d12\u002d10T20:31:17+00:00","e9795e5995fac72a5b62325eabbb8e097e620b5458025f1789aa5c2eb6647cdf":"2026\u002d12\u002d10T20:31:17+00:00","e9b8e3fb2d2b279d5797bffd8e62c0591b6c6a452fe4a4aea7074312e200a59d":"2026\u002d12\u002d11T20:31:13+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb18322d1750e9264dc4f30f4d2401debeaa23f8bb6e683ea5480fc6c840fca":"2026\u002d12\u002d12T20:31:14+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ec98185a443f0480bf02553686be0b54b08bf86e4f993a1dc8e967224ba12b73":"2026\u002d12\u002d08T20:31:23+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f5b8b1432c21d71e260a655ddfce46f89df33b17c77d9d48ac6fafc3554788a4":"2026\u002d12\u002d10T20:31:17+00:00","f82e1552b68c14cc3a3d4d43330ab3641726fb9ef6aa0de8d5ddebb789a9404c":"2026\u002d12\u002d12T20:31:14+00:00","f9595164877f66aaec2e7685c6a42cb56784bb26c0ee40d24b97dbf3db28bbaa":"2026\u002d12\u002d12T20:31:14+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00","fb598781b5d70f110d7109ff0589f7b1bf5c37188943cb6190a5a9a4ecf2b68d":"2026\u002d12\u002d08T20:31:23+00:00","fc9a902f53cf15fa64f92105463894c550c51abe782c6320589e794611fb9f9a":"2026\u002d12\u002d08T20:31:23+00:00","fcd8d5e7199a584aed19b04f1143bef86422143b911cbbbfa2de75c61c51657e":"2026\u002d12\u002d09T20:31:17+00:00","ff0dedbd63af35b2eea398807ab42331b48296fc48294f333e4bfb3d073a9147":"2026\u002d12\u002d10T20:31:17+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d12T20:31:14+00:00","previous_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","retry_floor":"none","since":"2026\u002d12\u002d11T20:21:13+00:00","status":"empty","until":"2026\u002d12\u002d12T20:31:14+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d12T20:31:14+00:00","previous_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","retry_floor":"none","since":"2026\u002d12\u002d11T20:21:13+00:00","status":"success","until":"2026\u002d12\u002d12T20:31:14+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d12T20:31:14+00:00","previous_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","retry_floor":"none","since":"2026\u002d12\u002d11T20:21:13+00:00","status":"empty","until":"2026\u002d12\u002d12T20:31:14+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d12T20:31:14+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d12T20:31:14+00:00","previous_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","retry_floor":"none","since":"2026\u002d12\u002d11T20:21:13+00:00","status":"success","until":"2026\u002d12\u002d12T20:31:14+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d12T20:31:14+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d12T20:31:14+00:00","previous_cutoff":"2026\u002d12\u002d11T20:31:13+00:00","retry_floor":"none","since":"2026\u002d12\u002d11T20:21:13+00:00","status":"success","until":"2026\u002d12\u002d12T20:31:14+00:00"}},"until":"2026\u002d12\u002d12T20:31:14+00:00"} -->
