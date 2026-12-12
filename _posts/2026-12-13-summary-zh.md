---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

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