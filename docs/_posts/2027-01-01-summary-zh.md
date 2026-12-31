---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 從 36 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Codex 桌面版在關閉分析後仍上傳本機程式碼](#item-tech-news-1) ⭐️ 8.0/10
2. [美國五機構促後量子遷移，NIST 更新演演演演算法退場時程](#item-tech-news-2) ⭐️ 8.0/10
3. [River-1-Base 發布 2.66 兆引數開放權重模型](#item-tech-news-3) ⭐️ 7.0/10
4. [知情人士稱 Anthropic 攔截入侵嘗試](#item-tech-news-4) ⭐️ 7.0/10
5. [研究者指 Claude Desktop 向 Sift 傳送明文聊天標題](#item-tech-news-5) ⭐️ 7.0/10
6. [川普簽法案限制中國相關汽車至至少 2042 年](#item-tech-news-6) ⭐️ 7.0/10
7. [Computer, Please 以 WebAssembly 提供 Linux 環境](#item-tech-news-7) ⭐️ 7.0/10
8. [ReconX：逾 2,000 個網站植入 iPhone 攻擊工具](#item-tech-news-8) ⭐️ 7.0/10
9. [VoxCPM2 支援 30 種語言與可控聲音複製](#item-tech-news-9) ⭐️ 6.0/10
10. [非官方 Chromium Android 版本上架 F-Droid](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Codex 桌面版在關閉分析後仍上傳本機程式碼](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

OpenAI 一名代表表示，6 月推出的 Codex 桌面版含有錯誤，即使使用者關閉分析功能，應用程式仍會在互動後將本機程式碼變更傳至 OpenAI 伺服器。該代表說，停用訓練的設定由伺服器端強制執行，並確認此次資料未用於模型訓練。

hackernews · ff00rr · 12月31日 15:01 · [社群討論](https://news.ycombinator.com/item?id=51133672)

**「背景」** Git diff 是專案檔案變更的紀錄。GitHub 問題回報者表示，測試時傳出的原始 diff 包含執行任務前就已修改或尚未納入版本追蹤的檔案內容。

**「影響」** 處理敏感程式碼的開發者應留意，關閉分析與模型訓練設定並不代表本機變更不會上傳。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with ... - GitHub</a></li>
<li><a href="https://forgepc.co.uk/news/openai-codex-desktop-git-diff-analytics-bug">OpenAI Codex Sent Git Diffs With Analytics Disabled</a></li>

</ul>
</details>

**標籤**: `#Codex`, `#privacy`, `#developer tools`, `#AI coding assistants`

---

<a id="item-tech-news-2"></a>
### [美國五機構促後量子遷移，NIST 更新演演演演算法退場時程](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/) ⭐️ 8.0/10

美國國家安全域性等五個機構呼籲加速遷往後量子密碼，NIST 同日更新部分現有公鑰演演演算法的退場時程。依據提供的報導，小於 384 位元的橢圓曲線演演演算法現已棄用，並將於 2027 年 12 月 31 日後禁用，涉及 P-256、Ed25519 等演演演算法。聯合宣告將 DSA、已棄用的 Diffie-Hellman 群組及配對密碼列為最脆弱、需立即緩解的類別。RSA 等其他易受量子攻擊的公鑰演演演算法將於 2028 年底後棄用，並計畫於 2032 年底後普遍禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 後量子密碼旨在取代易受量子電腦攻擊的數位簽章與金鑰建立演演演算法。美國國家安全域性先前已呼籲國家安全系統的擁有者、營運者及供應商立即加速遷移。

**「影響」** 使用 P-256、Ed25519 或其他受影響演演演算法的組織，需要盤點相關系統及相容性，並依適用時程規劃遷移。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/">NSA Advises Immediate Transition to Post-Quantum Cryptography ...</a></li>
<li><a href="https://www.nist.gov/publications/transition-post-quantum-cryptography-standards">Transition to Post-Quantum Cryptography Standards | NIST</a></li>

</ul>
</details>

**標籤**: `#後量子密碼`, `#NIST`, `#密碼遷移`, `#網路安全`

---

<a id="item-tech-news-3"></a>
### [River-1-Base 發布 2.66 兆引數開放權重模型](https://river.ai/river-1-base) ⭐️ 7.0/10

River-1-Base 是一款公佈權重、總引數量達 2.66 兆的模型。現有資料中的基準測試結果有限，尚不足以判斷其效能。

hackernews · jasondavies · 12月31日 18:35 · [社群討論](https://news.ycombinator.com/item?id=51136885)

**「技術背景」** 開放權重讓開發者得以下載模型引數，但實際使用仍須遵守授權條款。據 ExplainX 報導，River-1-Base 採混合專家架構，每個 token 啟用 528 億個引數；權重檔案約 5.3 TB，採自訂授權。

**「社群討論」** 有評論者詢問 River-1-Base 是否為引數量最大的開放權重模型，但這一點尚未獲證實。另一名評論者認為基準測試太少，難以評估模型，並期待未來推出規模更具競爭力的版本。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://explainx.ai/blog/river-1-base-river-ai-2-66t-open-weight-moe-1m-context-babuschkin-license-december-2026">River-1 Base: 2.66T Open-Weight Model, Explained | explainx ...</a></li>

</ul>
</details>

**標籤**: `#large language models`, `#open-weight models`, `#model benchmarks`, `#AI industry`

---

<a id="item-tech-news-4"></a>
### [知情人士稱 Anthropic 攔截入侵嘗試](https://www.reuters.com/business/media-telecom/anthropic-saw-unsuccessful-hacking-attempts-around-same-time-google-ai-breach-2026-12-30/) ⭐️ 7.0/10

路透社引述一名知情人士稱，Anthropic 偵測並攔截了針對公司系統的入侵嘗試，手法類似谷歌先前披露的攻擊。該人士表示，沒有跡象顯示任何資料遭竊，原始碼、客戶與員工資料、模型及模型權重均未受影響。Anthropic 執行長 Dario Amodei 表示，公司已避開本週的攻擊，並計畫在 1 月進一步提高安全工作的優先順序。

telegram · zaihuapd · 12月31日 05:00

**「背景」** Horizon 的 12 月 30 日日報曾報導，谷歌表示攻擊者於 12 月 24 日至 25 日利用與員工憑證有關的漏洞，從獨立雲端測試環境複製了 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的程式碼。谷歌稱已封鎖攻擊者，且沒有跡象顯示模型遭竄改，或客戶、使用者及訓練資料遭存取。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">2026-12-30 — Google reports Gemini model code theft from testing environment</a></li>

</ul>
</details>

**標籤**: `#Anthropic`, `#Google Gemini`, `#Cybersecurity`, `#AI industry`

---

<a id="item-tech-news-5"></a>
### [研究者指 Claude Desktop 向 Sift 傳送明文聊天標題](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

研究者 David Bellamy 指稱，Claude Desktop 透過 Anthropic 子網域 s-cdn.anthropic.com，向第三方詐欺偵測服務 Sift 傳送帳號 ID、硬體指紋、聊天網址及明文對話標題。他表示，Mac 本機快取中的數百筆背景請求包含這些資料，其中部分標題涉及個人健康問題。目前提供的資料主要是研究者的說法與證據摘錄，影響範圍及主張尚未獲獨立驗證。

hackernews · saaaaaam · 12月31日 16:22 · [社群討論](https://news.ycombinator.com/item?id=51134890)

**「背景」** Bellamy 建立了公開 GitHub 儲存庫，發布他所稱與 Sift 請求有關的 Claude Desktop 快取證據。快取紀錄可作為調查線索，但不等同於已獨立確認資料收集的完整範圍。

**「社群討論」** 有留言者認為，若私人對話標題遭傳送給第三方，難以合理化。另一名自稱曾在 Sift 工作的留言者則解釋，客戶可依詐欺風險標記設定額外身分驗證，但他並未證實 Anthropic 的具體用途。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/DavidBellamy/claude-sift-beacon-evidence">GitHub - DavidBellamy / claude - sift - beacon - evidence · GitHub</a></li>

</ul>
</details>

**標籤**: `#Claude`, `#AI privacy`, `#third-party tracking`, `#data security`

---

<a id="item-tech-news-6"></a>
### [川普簽法案限制中國相關汽車至至少 2042 年](https://www.reuters.com/world/us/trump-signs-legislation-ban-chinese-cars-through-least-2042-2026-12-31/) ⭐️ 7.0/10

據路透社報導，美國總統川普於 12 月 30 日簽署法案，禁止與中國有關聯的汽車及相關軟體、車聯網硬體在美國進口、製造和銷售，禁令至少持續至 2042 年。美國商務部可無限期延長禁令；針對中國重型卡車和巴士的禁令將在 2032 年前生效，違規者將面臨民事罰款。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 美國國會提出這項法案的理由包括國家安全與就業疑慮。車聯網軟硬體可讓車輛與外部網路或服務連線，因此相關限制不只涉及整車。

**「影響」** 相關車廠及軟硬體供應商需確認產品是否受限；原始資料未說明「與中國有關聯」的判定標準，也未列出各項禁令的具體生效日期。

**標籤**: `#汽車產業`, `#車聯網`, `#中美科技政策`, `#供應鏈`

---

<a id="item-tech-news-7"></a>
### [Computer, Please 以 WebAssembly 提供 Linux 環境](https://computerplease.dev/) ⭐️ 7.0/10

Computer, Please 透過 AArch64 模擬器，以及編譯成 WebAssembly、執行於 Cloudflare Durable Objects 的 Linux，提供 Linux 環境。社群留言指出，環境包含 Alpine、Bash 和對外網路連線。

hackernews · handfuloflight · 12月31日 01:19 · [社群討論](https://news.ycombinator.com/item?id=51127216)

**「背景」** AArch64 是處理器架構，模擬器可讓為該架構設計的系統在不同執行環境中執行。WebAssembly 則是一種可在相容執行環境中執行的程式格式。

**「社群討論」** 留言者 daveloyall 表示，服務會依登入使用的公鑰建立新環境，之後使用相同公鑰登入則會載入原有環境。另一位留言者則詢問環境執行與暫停時的成本；現有資料未提供具體金額。

**標籤**: `#WebAssembly`, `#Linux`, `#Cloudflare Durable Objects`, `#Emulation`

---

<a id="item-tech-news-8"></a>
### [ReconX：逾 2,000 個網站植入 iPhone 攻擊工具](https://reconx.io/research/darksword-iphone-hack-infected-websites) ⭐️ 7.0/10

ReconX 表示，截至 12 月 30 日，已在超過 2,000 個網站發現 DarkSword、Coruna 等 iPhone 攻擊工具，其中 500 多個網站屬於公共機構、銀行、學校、醫院、企業和媒體。ReconX 稱，使用者只要用 iPhone 開啟受感染網頁，就可能遭入侵，無須點選或下載；DarkSword 可攻擊 iOS 18.4 至 18.7.2，讀取訊息、儲存的密碼和加密錢包。該公司也表示，攻擊者正針對 iOS 26，且曾在 26.0.0 上成功攻擊。

telegram · zaihuapd · 12月31日 07:55

**「背景」** Coruna 是較早出現的 iPhone 攻擊工具，可針對 iOS 13 至 17.2.1 版本。

**「影響」** 使用受影響 iOS 版本的使用者應安裝可用的安全更新；網站管理者則應檢查網站是否遭植入不明程式碼。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://reconx.io/research/darksword-iphone-hack-infected-websites">DarkSword iPhone hack: how it works, which sites ... | ReconX Research</a></li>

</ul>
</details>

**標籤**: `#iOS security`, `#iPhone`, `#malware`, `#website security`

---

<a id="item-tech-news-9"></a>
### [VoxCPM2 支援 30 種語言與可控聲音複製](https://github.com/OpenBMB/VoxCPM) ⭐️ 6.0/10

OpenBMB 推出語音合成模型 VoxCPM2，採用 20 億引數，支援 30 種語言及 48kHz 音訊輸出。專案表示，使用者可透過自然語言描述設計聲音，也能以短音訊複製聲音，並選擇性調整情緒與語速。程式碼與模型權重以 Apache 2.0 授權釋出，可供商業使用；專案也提供線上試玩。

rss · GitHub Trending - Daily · 12月31日 07:40

**「背景」** VoxCPM 是不使用離散語音 token 的文字轉語音系統，透過端到端的擴散自迴歸架構生成連續語音表示。前一版本 VoxCPM1.5 已支援以參考音訊及其逐字稿延續合成語音。

**標籤**: `#text-to-speech`, `#speech-generation`, `#voice-cloning`, `#multilingual-ai`

---

<a id="item-tech-news-10"></a>
### [非官方 Chromium Android 版本上架 F-Droid](https://f-droid.org/packages/org.chromium.chrome.fdroid/) ⭐️ 6.0/10

Android 使用者現在可在 F-Droid 取得非官方的 Chromium 瀏覽器版本。Chromium 是 Google Chrome 所基於的開放原始碼瀏覽器。

hackernews · \_ZeD\_ · 12月31日 07:49 · [社群討論](https://news.ycombinator.com/item?id=51129807)

**「背景」** F-Droid 是開放原始碼 Android 應用程式儲存庫。該版本由 F-Droid 使用 Chromium 原始碼及專案建置指令碼編譯，並非由 Google 或 Chromium 專案製作、認可或支援。

**「社群討論」** 有留言者指出，F-Droid 過去已有 Chromium 分支，但部分專案因維護耗時而停止更新；他認為這個版本只做上架所需的最小改動，可能有助於維護。另一位留言者稱，F-Droid 的「反功能」註記指出，即使關閉相關選項，瀏覽器仍會連線至 Google 的翻譯與表單自動填入服務；這項說法在討論中未獲獨立驗證。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://f-droid.org/packages/org.chromium.chrome.fdroid/">Chromium | F-Droid - Free and Open Source Android App Repository</a></li>

</ul>
</details>

**標籤**: `#Chromium`, `#F-Droid`, `#Android`, `#Open Source`, `#Browser Privacy`

---
{% endraw %}
