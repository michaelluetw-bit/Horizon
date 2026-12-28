---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 從 34 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [OpenSSH 10.7 修正多項錯誤並回應傳統密碼學疑慮](#item-tech-news-1) ⭐️ 8.0/10
2. [中國首部人工智慧法草案提請審議](#item-tech-news-2) ⭐️ 8.0/10
3. [FastAPI 透過 FastMCP 支援 MCP](#item-tech-news-3) ⭐️ 8.0/10
4. [Cacti 漏洞在特定 nginx 配置下允許免登入建立管理員](#item-tech-news-4) ⭐️ 8.0/10
5. [Ansible 官方套件庫 Galaxy 傳出遭入侵](#item-tech-news-5) ⭐️ 8.0/10
6. [川普不簽署也不否決晶片出口管制法案，預計元旦成法](#item-tech-news-6) ⭐️ 7.0/10
7. [駭入 Starlink 使用者終端：SpaceX Odyssey 議程](#item-tech-news-7) ⭐️ 7.0/10
8. [日本放寬無駕駛座自駕車裝置規定](#item-tech-news-8) ⭐️ 7.0/10
9. [Claude Desktop 遭曝裝置檢查，Anthropic 稱已關閉測試](#item-tech-news-9) ⭐️ 7.0/10
10. [中國通報針對 Windows AI 開發環境的木馬](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7 修正多項錯誤並回應傳統密碼學疑慮](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 包含大量錯誤修正，其中一些涉及安全性；目前提供的資料未說明具體漏洞或受影響版本。據引述的發行說明，此版也是專案對傳統密碼學疑慮的初步回應，特別提到有限域密碼學與 256 位元素數域上的橢圓曲線密碼學，但摘錄未說明具體變更。

hackernews · hellcow · 12月28日 13:41 · [社群討論](https://news.ycombinator.com/item?id=51087429)

**「背景」** Horizon 的 12 月 7 日報曾報導，OpenSSH portable 的一項提交加入 ML-DSA-87 與 ECDSA P-384 複合簽章支援；當時尚不清楚會在哪個版本發布，目前提供的資料也未確認該功能是否包含在 10.7 中。

**「影響」** 使用 OpenSSH 的管理者可檢視完整發行說明，並確認所用發行版何時提供更新或安全修補；現有資料不足以判斷個別系統是否受影響。

**「社群討論」** 有使用者擔心發行版推送更新緩慢，而通訊兩端升級也可能需要時間。另有使用者詢問 ECDSA 的亂數來源與 nonce 重用是否仍需特別注意。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94">2026-12-07 — OpenSSH adds composite ML-DSA-87 and ECDSA P-384 signatures</a></li>

</ul>
</details>

**標籤**: `#OpenSSH`, `#security updates`, `#cryptography`, `#open source`

---

<a id="item-tech-news-2"></a>
### [中國首部人工智慧法草案提請審議](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中華人民共和國人工智慧法（草案）》12 月 28 日提請十四屆全國人大常委會第二十六次會議初次審議。草案共 6 章 81 條，涵蓋人工智慧發展、治理與國際合作，並要求建立全生命週期的安全風險防治體系及分類分級治理機制。草案也對不履行安全義務、導致安全風險或嚴重後果等行為規定法律責任。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 提請初次審議不代表法案已透過或生效。現有報導未說明具體生效時間或安全義務的細節。

**標籤**: `#人工智慧`, `#中國立法`, `#人工智慧治理`, `#安全監管`

---

<a id="item-tech-news-3"></a>
### [FastAPI 透過 FastMCP 支援 MCP](https://fastapi.tiangolo.com/tutorial/mcp/) ⭐️ 8.0/10

FastAPI 現在透過 FastMCP 支援 MCP，讓開發者能向 MCP 使用者端提供工具。現有資訊未列出支援版本或安裝條件。

hackernews · tiangolo · 12月28日 12:43 · [社群討論](https://news.ycombinator.com/item?id=51086720)

**「背景」** MCP 是讓使用者端呼叫伺服器工具的協定。FastAPI 檔案提醒，預設任何能連上 MCP 伺服器的人都能呼叫工具，而且 FastAPI 的依賴項（包括全域依賴項）不會套用到 MCP 工具。

**「影響」** 即使原有 API 端點已透過 FastAPI 依賴項要求身分驗證，開發者仍需另外保護 MCP 工具，並檢查僅以 Depends\(\) 宣告的引數是否被暴露給使用者端。

**「社群討論」** 一名留言者建議為代理程式使用短效、許可權範圍受限的憑證，而非保留長效權杖，以降低憑證外洩的影響。另一名使用者表示，已有 FastAPI 和 FastMCP 的使用者未必需要變更程式碼。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://fastapi.tiangolo.com/tutorial/mcp/">MCP - Model Context Protocol - FastAPI</a></li>

</ul>
</details>

**標籤**: `#FastAPI`, `#MCP`, `#AI agents`, `#API security`

---

<a id="item-tech-news-4"></a>
### [Cacti 漏洞在特定 nginx 配置下允許免登入建立管理員](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 1.2.0 至 1.2.31 被通報存在嚴重漏洞，在特定 nginx 與 PHP-FPM 配置下，攻擊者無須登入即可建立永久管理員帳號。漏洞嚴重度評分為 9.8，以 GHSA-qpc4-4j9q-wc9g 追蹤；目前尚無修復版本或 CVE 編號，概念驗證程式碼已公開，但尚無確認攻擊案例。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 是網路監控工具；在相關部署中，nginx 會將 PHP 請求交給 PHP-FPM 處理。這次漏洞的利用條件包括 nginx 在轉交請求前未檢查檔案是否存在。

**「管理者應對」** 受影響的管理者可限制 Cacti 存取、為處理 PHP 的 nginx 設定加入檔案存在性檢查，或設定 cgi.fix\_pathinfo=0，並審查帳號與 SNMP 字串。

<details><summary>參考連結</summary>
<ul>
<li>Cacti advisory describes an unauthenticated administrator bypass in versions 1.2.0 through 1.2.31 behind nginx and PHP-FPM | ForeThreat</li>

</ul>
</details>

**標籤**: `#Cacti`, `#security vulnerability`, `#nginx`, `#PHP-FPM`

---

<a id="item-tech-news-5"></a>
### [Ansible 官方套件庫 Galaxy 傳出遭入侵](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

安全公司 Lava 報告指出，Ansible 官方套件庫 Ansible Galaxy 遭到入侵，可能影響使用該登入服務下載套件的組織。目前提供的資料未說明受影響套件的範圍，也未證實有惡意套件遭到散佈。

hackernews · geerlingguy · 12月28日 17:00 · [社群討論](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是提供 Ansible collections 的官方套件庫。Lava 表示，該公司於 2026 年 12 月 26 日發現攻擊者利用零日漏洞入侵 Galaxy 的正式環境。

**「使用者影響」** 自 12 月 7 日起下載 Ansible Galaxy collections 的組織應檢查套件完整性；社群留言也提醒，透過映象或快取取得的套件應納入檢查。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>
<li><a href="https://securityonline.info/ansible-galaxy-compromise-zero-day/">Ansible Galaxy Compromise Tied to Zero-Day, Site Offline</a></li>

</ul>
</details>

**標籤**: `#Ansible`, `#supply chain security`, `#package registries`, `#open source`

---

<a id="item-tech-news-6"></a>
### [川普不簽署也不否決晶片出口管制法案，預計元旦成法](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

美國總統川普表示，他不會簽署《2026 年出口管制現代化法案》，但也不會否決；法案預計於 2027 年 1 月 1 日成為法律。他認為法案沒有必要，並稱其損害美中關係及美國國家安全。據轉載摘要，法案涵蓋先進 AI 晶片對中國的出口限制，以及透過境外雲端遠端使用受管制晶片的許可要求。不過，摘要所列具體條款及各項措施的實施時間，尚無法從所提供資料獨立核實。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 美國此前已有《2018 年出口管制改革法》及針對先進晶片的出口限制。Horizon 的 12 月 26 日日報曾報導，國會已透過一項新的管制法案，部分轉售商因限制無法合法出口手中的輝達晶片；如今川普表示將讓法案在未簽署的情況下成法。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.everycrsreport.com/reports/R48642.html">U.S. Export Controls and China : Advanced... - EveryCRSReport.com</a></li>
<li><a href="https://www.tomshardware.com/pc-components/gpus/nvidia-ai-chips-hit-glut-in-the-wake-of-fresh-us-government-restrictions-used-market-shocked-with-fewer-customers-to-buy-servers">2026-12-26 — Used Nvidia AI chips pile up amid tighter US export controls</a></li>

</ul>
</details>

**標籤**: `#晶片出口管制`, `#人工智慧晶片`, `#半導體產業`, `#美中科技政策`

---

<a id="item-tech-news-7"></a>
### [駭入 Starlink 使用者終端：SpaceX Odyssey 議程](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

Chaos Communication Congress 的一場議程探討了 Starlink 使用者終端的安全防護與駭入研究。所提供的資料未說明漏洞的技術細節或受影響的終端版本。

hackernews · ersinesen · 12月28日 13:07 · [社群討論](https://news.ycombinator.com/item?id=51086990)

**「背景」** 議程介紹指出，以往的攻擊需要對終端進行侵入式實體接觸；講者宣稱，這次展示的完整攻擊鏈只需要連入終端所在的區域網路。

**「社群討論」** 一名留言者指出，影片中提到研究人員向 SpaceX 回報後，該公司在同一天修復了 TFTP 服務程式。另一名留言者還聲稱 SpaceX 支付了 10 萬美元獎金，並邀請兩名學生協助強化其他軟體元件；這些說法在所提供資料中尚未獲得獨立證實。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal</a></li>

</ul>
</details>

**標籤**: `#Starlink`, `#embedded security`, `#vulnerability disclosure`, `#network security`

---

<a id="item-tech-news-8"></a>
### [日本放寬無駕駛座自駕車裝置規定](https://claypier.com/mlit-driverless-vehicle-safety-standards) ⭐️ 7.0/10

據報導，日本國土交通省修訂車輛安全標準，自 12 月 27 日起，手動駕駛速度不超過時速 6 公里的無駕駛座自動駕駛車，免裝方向盤、踏板及後視鏡等裝置。碰撞乘員保護標準則僅豁免無駕駛座貨車，乘用車與巴士仍須符合規定。修訂也引入聯合國 3 級及 4 級自動駕駛國際標準，要求安全性不低於有能力且謹慎的人類駕駛；新型車自 2027 年 1 月 30 日起適用，持續生產車型則自 2028 年 9 月 1 日起適用。

telegram · zaihuapd · 12月28日 02:34

**「背景」** 3 級自動駕駛要求駕駛人在系統提出請求時接手；4 級系統則可在限定執行條件下無須駕駛人接手。

**標籤**: `#自動駕駛`, `#日本`, `#車輛安全`, `#監管政策`

---

<a id="item-tech-news-9"></a>
### [Claude Desktop 遭曝裝置檢查，Anthropic 稱已關閉測試](https://x.com/WildVariable01/status/2137028909870858703) ⭐️ 7.0/10

有報導指出，Claude Desktop 的 Umber Finch 裝置檢查模組在 Windows 版離線測試中執行了 153 次系統查詢，產生包含 136 個欄位的報告，涵蓋裝置識別、硬體、代理與安全狀態等資訊。報導引述 Anthropic 表示，這是針對部分帳號、用於識別帳號農場及轉售行為的測試，未讀取聊天內容，且測試已關閉。上述測試結果及公司回應在提供的資料中尚未獨立證實；離線測試結果也不能直接證明實際上傳了哪些資料。

telegram · zaihuapd · 12月28日 03:28

**「背景」** 裝置指紋是利用硬體、系統設定及網路環境等特徵辨識裝置的方法，可用於防範濫用，但也可能引發隱私疑慮。報導另稱 Claude Code 命令列版本有不同的資料收集邏輯，包括帳號 ID、工作目錄及 Git 分支。

**「社群討論」** 一名 Hacker News 讀者指出，模組及其回傳報告採加密處理，使使用者難以檢視實際傳送的內容，並質疑這種部署方式；這些技術細節在提供的資料中尚未獨立證實。另有讀者詢問是否存在鍵盤側錄，但留言未提供確認證據。

**標籤**: `#Claude Desktop`, `#device fingerprinting`, `#privacy`, `#AI applications`

---

<a id="item-tech-news-10"></a>
### [中國通報針對 Windows AI 開發環境的木馬](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中國國家電腦病毒應急處理中心等機構表示，在境內發現一種針對 Windows 人工智慧開發環境的木馬，可竊取登入憑證並利用 CPU 和 GPU 算力挖礦。該木馬會偽裝成 Windows 系統服務，透過延遲休眠和反偵錯規避偵測；據稱可執行 7 款挖礦程式、挖掘 30 多種加密貨幣。受竊目標包括 Claude Code、Cursor IDE、Telegram、Discord，以及 18 款瀏覽器儲存的登入憑證。報導未說明木馬的傳播途徑或影響規模。

telegram · zaihuapd · 12月28日 06:00

**「背景」** Windows 系統服務可在背景執行，惡意程式偽裝成服務可能讓使用者較難察覺。應用程式與瀏覽器儲存的登入憑證若遭竊，可能使相關帳號及其中資料暴露。

**標籤**: `#網路安全`, `#惡意軟體`, `#AI 開發工具`, `#憑據竊取`, `#Windows`

---
{% endraw %}
