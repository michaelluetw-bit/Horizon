# Horizon 每日快遞 - 2026-12-11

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

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d11","frontiers":{"GitHub":"2026\u002d12\u002d10T20:31:17+00:00","Hacker News":"2026\u002d12\u002d10T20:31:17+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d10T20:31:17+00:00","RSS/Simon Willison":"2026\u002d12\u002d10T20:31:17+00:00","Telegram":"2026\u002d12\u002d10T20:31:17+00:00"},"recent":{"009ad2db95ef5b379d6f20a7189d2345ef08242464a967529a166217d1c62960":"2026\u002d12\u002d09T20:31:17+00:00","03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","06f0b5e1656dc94646ff3f7c12c4b67371758c6592e35f92be3eb89c188c0481":"2026\u002d12\u002d08T20:31:23+00:00","0b4cd0ca1e493d4083ed8c123d0a59dd6434056877f4df96346217c3b1d288be":"2026\u002d12\u002d08T20:31:23+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1a44dc3b2306d495e3f97adc649249b7c77fd6209363ef117b60bbe63206478f":"2026\u002d12\u002d10T20:31:17+00:00","1f083e2cc50c52781a210f06eadf43d561f0704a09f25d550a3d939e8f722a98":"2026\u002d12\u002d09T20:31:17+00:00","1f14e55da45bb6b4690c0f66a3c613f176b23be4b466de02e64e18d0b1481ccc":"2026\u002d12\u002d08T20:31:23+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","2b8a7a443944804da26cb992d054d0da048f1697d2cea7ececf51bad132bcb9e":"2026\u002d12\u002d10T20:31:17+00:00","2b9637ed6b524f438b65a47045b16f00cff324f789f2fe7154cc8b02b2aa92e7":"2026\u002d12\u002d10T20:31:17+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","3199abdd778d20b02a7de45d429e17a1eb7944de6037f6bd2debfb6f98883230":"2026\u002d12\u002d09T20:31:17+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","3509e40fc6810fb9241fc86664f058bb6a9f5c6906218cbed389ddebe6210535":"2026\u002d12\u002d09T20:31:17+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3cf69ffa9cf08473186710b17aa4c0464f77835f3d5424d0319540d02ba89048":"2026\u002d12\u002d08T20:31:23+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","3e9a02010f0fa3c55094ad4cf336cff1021e0188a528453a1ea12521fe81dc20":"2026\u002d12\u002d10T20:31:17+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4141288db6d876e4722e5df1d8d7c164bbb0a53b006800452b16e46bb9ff64fb":"2026\u002d12\u002d10T20:31:17+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","47259cd067e598e601d8d26bee85f0c63fb600fc3d0b2f293d1ba6a82834114f":"2026\u002d12\u002d08T20:31:23+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","49b7cda2183383fa0b4315a371b876014c01abb843808280240e3eab4e1ac8b5":"2026\u002d12\u002d10T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","4cdf46bfaf563c47678ae5af15d7e18a2ca3f98359a01c755b056e58da5bf757":"2026\u002d12\u002d10T20:31:17+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","52cbac0a199b29e47201f505e07f2b49f6448987bbf598a9007e330300c5789f":"2026\u002d12\u002d08T20:31:23+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","568042210e8049035790e0182a03d849c26ed9a88a52afb8042cc17e889dd3c3":"2026\u002d12\u002d10T20:31:17+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5b733ad4be815b32dd637caca9551894ccbd380b2d5ad1acb8740324d51dbad4":"2026\u002d12\u002d08T20:31:23+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cba86163183754f20a23f9537f47c91e833d99dcd3919257ec2058906cc8065":"2026\u002d12\u002d09T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","5e46c5dcef33a94ba565e8f5881e88b0cda5319f054257703d7682cb96ea39ba":"2026\u002d12\u002d08T20:31:23+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","62b0e8b1bc78e3b48f626bb6d405fc7b448edf817ff9576840443ddfd2581ecf":"2026\u002d12\u002d10T20:31:17+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6be3adf1d530231a097e58fed4f8d1e4edba40e871722a1dc05b39518773bd00":"2026\u002d12\u002d10T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","738111ebc8c098c67d3480294a075c26b44a9d8f793cae194ab97776d7f11585":"2026\u002d12\u002d09T20:31:17+00:00","7475a6cbd24d55c46a0a2601e5650cb39fb5484ee2d6505091e17fa8e5c09763":"2026\u002d12\u002d10T20:31:17+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","7946528c84187b22b57cbef5848a16b4830b7adfc726381c355ccfee4165c046":"2026\u002d12\u002d09T20:31:17+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7a1bc279da0579764ca8d0bf4a5e0721e6e9036027ad9ac8a127dec68a630e5a":"2026\u002d12\u002d10T20:31:17+00:00","7a806a3265d1ab8c698be28a6b2e8b3f056494b210a4fb967fb254ce89173c47":"2026\u002d12\u002d08T20:31:23+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8189c0b90e0159e5c5302d0a808dac966060370a2a10dafd83d4054cea027243":"2026\u002d12\u002d08T20:31:23+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","83fd3c2bb1c4eb482f73144d956cf4ea43e3aa7ce49d62370a7a67202e24a5e1":"2026\u002d12\u002d09T20:31:17+00:00","84418a7340c827b09923dcd54e7d6f819cea4cea6743e1a235fe55813035dca6":"2026\u002d12\u002d09T20:31:17+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","8799b1f76cc2005542a463d13598217b404cbb0ab6f6deec233af22630e02781":"2026\u002d12\u002d09T20:31:17+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","8e059d764e43580c8fa11d380c092c14576ee6595c960aee996388984bafb178":"2026\u002d12\u002d09T20:31:17+00:00","8f7f77581b16f5396c395deb5af807411bc651e373a51e1b04da607b8ccb623e":"2026\u002d12\u002d09T20:31:17+00:00","913e652e9ba5179be8a4048bb82cf73c03bcce9e79850353bee6fa56596760c1":"2026\u002d12\u002d10T20:31:17+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","966960b6837ced5170b823d9623b337e2993bc30c3f50ab902da9de1cdeda1a3":"2026\u002d12\u002d10T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9d572df658b6fd53ff706b281cd88aa970bc3b98ba02499a36e78a3b3d175fa1":"2026\u002d12\u002d08T20:31:23+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a235107a97b7fdc46b81e38f0f60921aa78ce2fdefb6605a3089dcd7c94f68b4":"2026\u002d12\u002d09T20:31:17+00:00","a4bb29b6083e706fc463c9a4e2a0830a095864fbb56bda65a76d87156227c4db":"2026\u002d12\u002d09T20:31:17+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","a6f61dcfd2d3825b627159302e139aafd187c2a707343eadad98398d63102843":"2026\u002d12\u002d08T20:31:23+00:00","a745f65275a8965d849f42065de90b06ca68b1da020b3e7077a381d4c815c95e":"2026\u002d12\u002d09T20:31:17+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b38a5f4b1cfc9fa438b3b5f2ff28531fe12a143ad5d5bad0c6a5799992d5767a":"2026\u002d12\u002d09T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","baa0797de87ff11314b5bdb613c4e51eeb38c3a7d0f6437f3a34e1fa81832d99":"2026\u002d12\u002d09T20:31:17+00:00","bad61ce862d2fdb409715dfd525df9c9b384cb87dfd2b2414a1e0d6fb26269ef":"2026\u002d12\u002d09T20:31:17+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c0248ee43daebb203ee736656eb4437df93d2db38574814bb025ef9b3b7bd3fa":"2026\u002d12\u002d08T20:31:23+00:00","c12a3e57f3bc612fa115b74065e2bcfcbef6f3773df369e6029c59fd6961a77b":"2026\u002d12\u002d10T20:31:17+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cc3eff7f859bfee4709b7e891790222c6ebbac8715c8effc09865e74981120fa":"2026\u002d12\u002d08T20:31:23+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d0361ab7fe203c06d9947fcdb2cc20b00a0debf4b1b8c49d24d957547014c9c7":"2026\u002d12\u002d09T20:31:17+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d4f61875a7a83a32f0ed2b9984c658ef7c46042c8f24ba7099aafd2d167c3868":"2026\u002d12\u002d08T20:31:23+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","da480422c2ada585563988a08b77c67bce67bf3800c126364c4d80fd86fad23f":"2026\u002d12\u002d08T20:31:23+00:00","da8d976de82e5f8e2c48286438f2cd20fcb46e094e5760103a3022d30bc3e42f":"2026\u002d12\u002d10T20:31:17+00:00","dce0dbd1148cc3a5bbd1b7449838bc670ea7621edc2f628e6d75ee80744a2f92":"2026\u002d12\u002d08T20:31:23+00:00","e8b9ff567dac965510035a8060a2e34e5515adfc191f4295b9f89e07a626e4bf":"2026\u002d12\u002d10T20:31:17+00:00","e9795e5995fac72a5b62325eabbb8e097e620b5458025f1789aa5c2eb6647cdf":"2026\u002d12\u002d10T20:31:17+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ec98185a443f0480bf02553686be0b54b08bf86e4f993a1dc8e967224ba12b73":"2026\u002d12\u002d08T20:31:23+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f5b8b1432c21d71e260a655ddfce46f89df33b17c77d9d48ac6fafc3554788a4":"2026\u002d12\u002d10T20:31:17+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00","fb598781b5d70f110d7109ff0589f7b1bf5c37188943cb6190a5a9a4ecf2b68d":"2026\u002d12\u002d08T20:31:23+00:00","fc9a902f53cf15fa64f92105463894c550c51abe782c6320589e794611fb9f9a":"2026\u002d12\u002d08T20:31:23+00:00","fcd8d5e7199a584aed19b04f1143bef86422143b911cbbbfa2de75c61c51657e":"2026\u002d12\u002d09T20:31:17+00:00","ff0dedbd63af35b2eea398807ab42331b48296fc48294f333e4bfb3d073a9147":"2026\u002d12\u002d10T20:31:17+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d09T20:21:17+00:00","status":"empty","until":"2026\u002d12\u002d10T20:31:17+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d09T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d10T20:31:17+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d09T20:21:17+00:00","status":"empty","until":"2026\u002d12\u002d10T20:31:17+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d10T20:31:17+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d09T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d10T20:31:17+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d10T20:31:17+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d10T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","retry_floor":"none","since":"2026\u002d12\u002d09T20:21:17+00:00","status":"success","until":"2026\u002d12\u002d10T20:31:17+00:00"}},"until":"2026\u002d12\u002d10T20:31:17+00:00"} -->
