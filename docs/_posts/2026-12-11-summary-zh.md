---
layout: default
title: "Horizon Summary: 2026-12-11 (ZH)"
date: 2026-12-11
lang: zh
---

> 從 32 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [OpenAI 發表文字浮水印技術 textGrain](#item-tech-news-1) ⭐️ 8.0/10
2. [iDroid 專案嘗試在 Android 上執行 iOS 27](#item-tech-news-2) ⭐️ 7.0/10
3. [Cloudflare 將在比利時停止提供 1.1.1.1](#item-tech-news-3) ⭐️ 7.0/10
4. [Datasette 新外掛支援本機執行 Qwen 模型](#item-tech-news-4) ⭐️ 7.0/10
5. [研究者稱以 Lean 4 驗證布林函式對稱 q 穩定性猜想](#item-tech-news-5) ⭐️ 7.0/10
6. [AISI：Kimi K3.1 Pro 模擬網攻表現與 Claude Mythos 5 相當](#item-tech-news-6) ⭐️ 7.0/10
7. [傳 DeepSeek 擬赴科創板上市，目標估值 2500 億美元](#item-tech-news-7) ⭐️ 7.0/10
8. [美國《TRACE 法案》擬要求特定 AI 模型使用者身分核驗](#item-tech-news-8) ⭐️ 7.0/10
9. [長江儲存傳將在武漢新建四座工廠](#item-tech-news-9) ⭐️ 7.0/10
10. [丹麥社群平臺 Theta 兩天超越兩年使用者目標](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [OpenAI 發表文字浮水印技術 textGrain](https://cdn.openai.com/pdf/5355b4b4-9738-4fb1-9027-5c1cbbc4200c/textgrain-entropy-calibrated-watermarking-for-language-model-text-dec-2026.pdf) ⭐️ 8.0/10

OpenAI 與賓夕法尼亞大學、耶魯大學研究人員發表論文，介紹文字浮水印技術 textGrain。研究人員報告，未經編輯的 GPT-5.4 浮水印文字檢出率約為 90%；隨機刪除 20% 的單字後降至 47.26%，但仍高於 SynthID-Text 和 TextSeal。textGrain 已用於歐盟地區符合條件的 ChatGPT 與 Codex 文字輸出；API 客戶也可在支援的模型上自願啟用，來源未提供誤判率。

telegram · zaihuapd · 12月10日 06:30

**「背景」** Horizon 10 月 6 日的日報曾報導，OpenAI 為配合《歐盟人工智慧法案》，宣佈將為歐盟部分 ChatGPT 與 Codex 文字加入隱形水印，並開放研究機構申請檢測工具。此次論文進一步介紹所用的 textGrain 技術及其測試結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/eu-text-provenance/">2026-10-06 — OpenAI 將在歐盟為部分 AI 生成文字新增隱形水印</a></li>

</ul>
</details>

**標籤**: `#AI watermarking`, `#language models`, `#AI detection`, `#research`

---

<a id="item-tech-news-2"></a>
### [iDroid 專案嘗試在 Android 上執行 iOS 27](https://github.com/tiann/iDroid) ⭐️ 7.0/10

iDroid 專案以在 Android 上作為應用程式執行 iOS 27 為目標。由於未提供專案原文，目前無法確認其實作方式、相容裝置或支援範圍。

hackernews · jeswin · 12月10日 04:39 · [社群討論](https://news.ycombinator.com/item?id=50833569)

**「技術背景」** iDroid 的程式碼包含 Android 應用程式、ikernel、韌體準備工具與 GPU 繪圖路徑。自行建置需要配備 Xcode 的 Mac，以 iOS SDK 編譯在 iOS 內執行的元件，另外也需要 Android SDK、NDK 29 等工具。

**「社群討論」** 一名留言者表示實測能執行 iOS，但返回手勢、相機與 Wi-Fi 均有問題，現階段較適合展示而非日常使用。另一名留言者認為，若能在一般 ARM 硬體上執行自動化 iOS 測試，可能對開發者有吸引力；這項用途目前仍屬推測。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/tiann/iDroid">GitHub - tiann/iDroid</a></li>
<li><a href="https://idroid.run/">iDroid — Open an app. You&#x27;re in iOS.</a></li>

</ul>
</details>

**標籤**: `#iOS`, `#Android`, `#Operating Systems`, `#Developer Tools`

---

<a id="item-tech-news-3"></a>
### [Cloudflare 將在比利時停止提供 1.1.1.1](https://blog.cloudflare.com/1111-withdrawal-from-belgium/) ⭐️ 7.0/10

Cloudflare 宣佈，自 2027 年 1 月 2 日起，在比利時停止提供 1.1.1.1 公共 DNS 解析服務，IP 位址定位在比利時的使用者屆時將無法透過該服務解析網域名稱。布魯塞爾法語商業法院應 DAZN 與 The 12th Player 的請求，要求 Cloudflare、Google 和 Cisco 透過公共 DNS 封鎖涉嫌侵權網站，違者每日罰款 10 萬歐元；Cloudflare 表示已提出上訴。

hackernews · janee · 12月10日 10:10 · [社群討論](https://news.ycombinator.com/item?id=50836021)

**「背景」** DNS 解析服務會將網域名稱轉換為裝置連線所需的 IP 位址。布魯塞爾法語商業法院應 DAZN 與 The 12th Player 請求，要求 Cloudflare、Google 和 Cisco 透過公共 DNS 封鎖涉嫌侵權網站，違令者每天罰款 10 萬歐元；Cloudflare 表示已提起上訴。

**「使用者影響」** 比利時使用者若繼續使用 1.1.1.1，將無法透過該服務解析網域名稱，因此需要改用其他 DNS 解析服務；DNS 設定無法輕易更改的裝置可能較難因應。

**「社群討論」** 有評論者擔心，路由器、恆溫器和感測器等裝置可能硬編碼 1.1.1.1，或因設定方式已不可考而難以更換 DNS，導致網域解析失敗且原因不明。另一位評論者則批評在 DNS 解析層執行封鎖的做法。

**標籤**: `#DNS`, `#Cloudflare`, `#Internet regulation`, `#Network infrastructure`

---

<a id="item-tech-news-4"></a>
### [Datasette 新外掛支援本機執行 Qwen 模型](https://simonwillison.net/2026/Dec/9/running-local-llms/) ⭐️ 7.0/10

Datasette 新推出 datasette-llama-server 外掛，透過 llama.cpp 的 llama-server 子程式提供本機模型，供使用者經由 Datasette Agent 提問。Simon Willison 示範使用 Qwen 3.5 4B（2.7 GB）和 Qwen 4 35B-A3B（58.8 GB）探索資料、回答問題，並搭配 Datasette Apps 建立自訂儀錶板。模型安裝完成後，這些操作即可完全離線執行。

rss · Simon Willison · 12月9日 23:56

**「背景」** Datasette 提供資料探索環境；Datasette Agent 可用來向模型傳送提示，Datasette Apps 則可用於建立自訂儀錶板。

**「使用影響」** Datasette 使用者可以離線進行模型輔助的資料探索與儀錶板建立，但需先安裝模型，並考量模型檔案所需的儲存空間。

**標籤**: `#Datasette`, `#Local LLMs`, `#llama.cpp`, `#Data Analysis`

---

<a id="item-tech-news-5"></a>
### [研究者稱以 Lean 4 驗證布林函式對稱 q 穩定性猜想](https://arxiv.org/abs/2612.11578) ⭐️ 7.0/10

Adel Javanmard、Vahab Mirrokni 和 David P. Woodruff 在 arXiv 論文中聲稱，已證明布林函式對稱 q 穩定性猜想在 q∈\[1/2,9\]、相關係數 ρ∈\[-1,1\] 時成立。作者並稱相關定理已用 Lean 4 完成形式化驗證，程式碼發布於 google-research 的 GitHub 儲存庫，且 q 範圍的兩個端點均無法再放寬。

telegram · zaihuapd · 12月10日 08:30

**「背景」** 對稱 q 穩定性用來研究布林函式在輸入受到雜訊幹擾時的表現。這項猜想探討：只取決於單一輸入位元的「獨裁函式」，是否在平衡布林函式中達到最大的對稱 q 穩定性。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://vibemathlab.com/news/q-stability-conjecture-lean-google-gemini-billion-lines-2026-12">q-stability conjecture proved to q = 9 in 1.78 billion lines ...</a></li>
<li><a href="https://arxiv.org/pdf/2410.10147">Local Optimality of Dictator Functions with</a></li>
<li><a href="https://www.researchgate.net/publication/384928936_Local_Optimality_of_Dictator_Functions_with_Applications_to_Courtade--Kumar_and_Li--Medard_Conjectures">(PDF) Local Optimality of Dictator Functions with Applications to...</a></li>

</ul>
</details>

**標籤**: `#布林函式`, `#形式化驗證`, `#Lean 4`, `#理論電腦科學`

---

<a id="item-tech-news-6"></a>
### [AISI：Kimi K3.1 Pro 模擬網攻表現與 Claude Mythos 5 相當](https://x.com/AISecurityInst/status/2130331607638872158) ⭐️ 7.0/10

英國 AI 安全研究所（AISI）表示，月之暗面的 Kimi K3.1 Pro 在三項模擬網路攻擊測試中的表現與 Claude Mythos 5 相當，是首個達到此水準的開放權重模型。在 Doing Life 測試中，Kimi 10 次嘗試成功 3 次，Mythos 5 成功 2 次；Kimi 在另一項較難測試中 10 次成功 1 次，兩者都未攻破 Zero Energy。測試直接使用 API，未進行越獄或修改，Kimi 也未拒絕任何駭客任務。AISI 提醒，測試沒有主動防禦且嘗試次數有限，因此無法排除模型間的細微差異，也不足以確定真實攻擊能力。

telegram · zaihuapd · 12月10日 10:00

**「背景」** 開放權重模型公開模型引數，閉源模型則通常不公開。英國 AI 安全研究所持續追蹤兩類模型在攻擊性網路任務上的能力差距；該所先前在 7 月估計差距為 4 至 7 個月，並表示這項差距大致維持不變。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://x.com/AISecurityInst/status/2130331607638872158">AI Security Institute (AISI) on X: &quot;Kimi K3.1 Pro performs ...</a></li>

</ul>
</details>

**標籤**: `#AI安全`, `#網路攻擊`, `#開放權重模型`, `#模型評測`

---

<a id="item-tech-news-7"></a>
### [傳 DeepSeek 擬赴科創板上市，目標估值 2500 億美元](https://www.reuters.com/world/china/deepseek-weighs-250-billion-ipo-valuation-filing-by-early-february-people-say-2026-12-10/) ⭐️ 7.0/10

路透社援引知情人士稱，DeepSeek 計畫在 2027 年 2 月 6 日前提交上海科創板上市申請，目標估值約 2500 億美元。知情人士預計，若監管審核加快，DeepSeek 有望在 2027 年年中上市，但時間表和估值均尚未敲定。DeepSeek 在 2026 年 10 月完成融資後的估值超過人民幣 6000 億元，約合 900 億美元。

telegram · zaihuapd · 12月10日 12:15

**「背景」** Horizon 9 月 25 日的日報曾報導，DeepSeek 正推進第二輪融資及上交所上市計畫；此次訊息進一步指向科創板，並提出申請期限與目標估值，但計畫尚未定案。

**「社群討論」** 有留言者認為 DeepSeek 的模型按 token 計價且不需訂閱，價格划算；另有留言者質疑，傳出的目標估值相對其營收是否過高，但所引營收數字未獲來源證實。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://weibo.com/1642634100/RjAoNli86">2026-09-25 — 🤖 DeepSeek 年化營收破 10 億美元，調價未造成客戶流失</a></li>

</ul>
</details>

**標籤**: `#DeepSeek`, `#人工智慧`, `#科創板`, `#IPO`, `#企業估值`

---

<a id="item-tech-news-8"></a>
### [美國《TRACE 法案》擬要求特定 AI 模型使用者身分核驗](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) ⭐️ 7.0/10

美國兩黨議員提出《TRACE 法案》，擬要求程式碼與模型託管平臺核驗並登記特定 AI 模型、智慧體及駭客工具上傳或下載者的身分。適用物件包括與中國、伊朗、北韓等「受關注國家」相關的工具，以及能力規模達美國商務部所定門檻的模型。依草案，未履行義務的平臺最高可罰 5 萬美元，違規個人最高可罰 1 萬美元；目前仍只是立法提案。

telegram · zaihuapd · 12月10日 13:22

**「背景」** KYC（認識你的客戶）是服務提供者確認使用者身分的機制。開放權重模型則會公開可供下載的模型權重，讓使用者自行部署。

**「可能影響」** 若法案透過，GitHub、Hugging Face 等託管平臺及其使用者在上傳或下載符合條件的模型與工具前，可能需要完成身分核驗；具體適用門檻及最終影響仍不確定。

**標籤**: `#AI 監管`, `#開源模型`, `#身份核驗`, `#美國立法`, `#網路安全`

---

<a id="item-tech-news-9"></a>
### [長江儲存傳將在武漢新建四座工廠](https://equity.jiji.com/market_watch/2026120800504) ⭐️ 7.0/10

多名知情人士稱，中國 NAND 快閃記憶體廠商長江儲存（YMTC）計畫在武漢新建四座工廠，自 2027 年起陸續建成，工廠總數將增至七座。報導未提供新增產能或投資規模；若長江儲存增產，可能對 NAND 價格造成下行壓力，影響鎧俠控股等廠商。

telegram · zaihuapd · 12月10日 15:53

**「先前擴廠規劃」** 先前報導引述專案規劃人員指出，長江儲存武漢第四座廠預定於 2027 年動工，第三座廠則預計在 2026 年底前開始晶圓生產。此次報導稱，規劃中的廠房總數將增至七座。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://eastasiabrief.com/semiconductors/ymtc-targets-70-domestic-tool-share-300-layer-wuhan-1213">YMTC targets 70% domestic tool share for 300-layer Wuhan fab</a></li>

</ul>
</details>

**標籤**: `#長江儲存`, `#NAND 快閃記憶體`, `#半導體制造`, `#供應鏈`

---

<a id="item-tech-news-10"></a>
### [丹麥社群平臺 Theta 兩天超越兩年使用者目標](https://maccus.fr/en/theta-danish-social-network/) ⭐️ 6.0/10

據報導，丹麥非營利社群平臺 Theta 在兩天內就超越了原定兩年達成的使用者目標。現有資訊未列出具體使用者數，也無法確認這些使用者是否會持續使用平臺。

hackernews · qznc · 12月10日 11:14 · [社群討論](https://news.ycombinator.com/item?id=50836606)

**「背景」** Facebook 社團讓成員圍繞共同興趣或地方事務交流。一名留言者表示，在丹麥，學校、足球俱樂部與鄰裡團體使用社團組織活動，讓一些人難以離開 Facebook。

**「社群討論」** 一名留言者認為，Theta 主打的社團功能可能吸引仰賴 Facebook 組織學校、球隊和鄰裡活動的人。另有留言者質疑，初期註冊熱潮能否轉化為長期留存，以及捐款收入是否足以支撐平臺營運。

**標籤**: `#social networks`, `#nonprofit technology`, `#user adoption`, `#online communities`

---