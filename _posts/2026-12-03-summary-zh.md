---
layout: default
title: "Horizon Summary: 2026-12-03 (ZH)"
date: 2026-12-03
lang: zh
---

> 從 41 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [亞馬遜推出開放權重模型 Ergo](#item-tech-news-1) ⭐️ 8.0/10
2. [Astral 推出 Python 型別檢查工具 ty 1.0](#item-tech-news-2) ⭐️ 8.0/10
3. [騰訊擬轉移至多半數輝達預算，阿里與位元組加碼國產晶片](#item-tech-news-3) ⭐️ 8.0/10
4. [AT Protocol 的 Spaces 私有資料協定進入公測](#item-tech-news-4) ⭐️ 7.0/10
5. [OpenAI 公佈網路安全模型 GPT-6.2 Cyber](#item-tech-news-5) ⭐️ 7.0/10
6. [Outlook 中斷近一天，微軟預估商業雲營收增速受影響](#item-tech-news-6) ⭐️ 7.0/10
7. [中科院空天院實驗達成 1 Tbps 雷射通訊下行速率](#item-tech-news-7) ⭐️ 7.0/10
8. [小米發布多視角生成與編輯模型 Xiaomi-Robotics-U1](#item-tech-news-8) ⭐️ 7.0/10
9. [程式碼生成插圖的可編輯性與視覺品質之爭](#item-tech-news-9) ⭐️ 6.0/10
10. [尋找 ISP 路由器憑證，引發自備裝置討論](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [亞馬遜推出開放權重模型 Ergo](https://www.aboutamazon.com/amazon-ergo) ⭐️ 8.0/10

亞馬遜在 re:Invent 大會推出首個自研開放權重模型 Ergo，採用混合專家（MoE）架構，總引數為 1.1 兆，每個 token 啟用 550 億引數。Ergo 已在 Amazon Bedrock 上線，輸入每百萬 token 收費 1 美元，輸出收費 3 美元。亞馬遜宣稱其基準測試表現位居開放權重模型前兩名，執行程式碼的成本也低於部分競爭模型；所提供資料沒有獨立比較結果佐證這些說法。

hackernews · mtw14 · 12月1日 17:52 · [社群討論](https://news.ycombinator.com/item?id=50718402)

**「背景」** 開放權重模型讓使用者取得模型引數，並可在供應商服務以外的運算環境部署，但使用範圍仍受授權條款約束。混合專家（MoE）架構則在處理每個 token 時，只啟用部分模型引數，因此總引數量與每次運算啟用的引數量不同。

**「社群討論」** 有使用者指出，授權條款禁止刻意繞過安全措施或模型對齊機制，以啟用亞馬遜停用或違反政策的功能，因此質疑它是否符合開放權重的定義。另有使用者回報 Bedrock 的輸出吞吐量在負載下從每秒 400 token 降至 21 token，但這只是個別觀察。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.cnbc.com/2026/12/01/aws-ergo-open-weight-ai-model.html">AWS releases open-weight Ergo AI model after China crackdown...</a></li>

</ul>
</details>

**標籤**: `#artificial-intelligence`, `#open-weights`, `#model-licensing`, `#amazon`

---

<a id="item-tech-news-2"></a>
### [Astral 推出 Python 型別檢查工具 ty 1.0](https://astral.sh/blog/ty-1.0) ⭐️ 8.0/10

Astral 推出 Python 型別檢查工具與語言伺服器 ty 1.0，並建議用於正式環境。Astral 表示，ty 已是 OpenAI 預設且部署最廣的型別檢查工具；OpenAI 內部遷移後的中位數速度提升為 24 倍，記憶體峰值使用量降低 73%。ty 內建 Django 支援，但必須另行安裝 django-types 套件。

hackernews · burntsushi · 12月1日 16:55 · [社群討論](https://news.ycombinator.com/item?id=50717444)

**「背景」** Python 型別檢查器可根據程式碼中的型別註記，在執行前找出可能的型別錯誤；語言伺服器則讓編輯器能提供程式碼補全與診斷等功能。

**「社群討論」** 一名開發者指出，ty 在 Python 型別相容性測試中的透過率已從其先前評估時的 53% 提升至 97%，值得重新評估；另一名使用者則批評發布文章的效能圖表標示不清，難以對照資料。也有開發者提醒，為 Django 專案進行型別檢查可能需要調整程式碼寫法。

**標籤**: `#Python`, `#type checking`, `#language servers`, `#developer tools`

---

<a id="item-tech-news-3"></a>
### [騰訊擬轉移至多半數輝達預算，阿里與位元組加碼國產晶片](https://www.reuters.com/business/retail-consumer/tencent-alibaba-bytedance-shift-nvidia-budgets-domestic-chips-after-us-curbs-2026-12-02/) ⭐️ 8.0/10

據路透報導，美國收緊海外資料中心高階運算資源租用限制後，騰訊、阿里巴巴和位元組跳動計畫將部分 2027 年輝達晶片及運算預算轉向中國國產方案。騰訊原計畫投入至少人民幣 300 億元採購輝達晶片，如今擬將至多一半預算轉投國內，增加採購華為與燧原科技產品。阿里將增加使用自研平頭哥晶片；位元組則在加碼自研的同時，繼續採購華為及寒武紀晶片。不過，先進製程代工與國內擴產受限，國產產能短期內仍難滿足需求。

telegram · zaihuapd · 12月2日 05:34

**「背景」** Horizon 10 月 2 日的日報曾報導，騰訊與甲骨文簽訂約 70 億美元、為期五年的租約，在東南亞資料中心租用約 10 萬枚 AI 晶片，以因應美國對中國企業直接購買晶片的限制。此次美國進一步收緊海外資料中心高階運算資源的租用限制。

**「影響」** 報導指出，騰訊明年總支出預計回落，阿里也可能下調其 20 吉瓦資料中心長期目標；這些變化仍屬預期，並非已確定的結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.ft.com/content/8799b33d-f07c-4a03-82f0-bf5d3d1d29e9">2026-10-02 — 騰訊向甲骨文租用 10 萬枚 AI 晶片</a></li>

</ul>
</details>

**標籤**: `#AI chips`, `#Nvidia`, `#China`, `#semiconductors`, `#technology policy`

---

<a id="item-tech-news-4"></a>
### [AT Protocol 的 Spaces 私有資料協定進入公測](https://atproto.com/blog/the-spaces-public-beta-is-now-live) ⭐️ 7.0/10

AT Protocol 的 Spaces 私有資料協定已開放公開測試，讓開發者能建立向特定群組分享資料的應用程式，而不必將內容公開給整個網路。資料仍儲存在使用者的個人資料伺服器（PDS）上，並與特定 space 繫結；該 space 的成員可以獲得讀取許可權。Spaces 主要是供開發者建置應用的基礎架構，而非直接面向一般使用者的功能。

hackernews · pfraze · 12月1日 19:07 · [社群討論](https://news.ycombinator.com/item?id=50719485)

**「背景」** AT Protocol 是 Bluesky 使用的開放協定，使用者資料存放在個人資料伺服器（PDS）上。此前，透過該協定發布的資料均為公開內容，並會在公開網路中廣泛映象。

**「社群討論」** 一名留言者表示，自己曾與朋友使用 Spaces 的 alpha 版本製作小型應用，體驗良好。另一名留言者則希望程式碼託管服務 Tangled 能支援私有儲存庫，認為這會消除採用該服務的一項障礙。

**標籤**: `#ATProto`, `#decentralized protocols`, `#privacy`, `#beta release`

---

<a id="item-tech-news-5"></a>
### [OpenAI 公佈網路安全模型 GPT-6.2 Cyber](https://x.com/OpenAI/status/2127923202923860274) ⭐️ 7.0/10

OpenAI 公佈網路安全模型 GPT-6.2 Cyber，稱其網路安全能力更強、Token 使用效率更高，但未提供基準測試或技術細節。符合條件的客戶將可透過 OpenAI API、Codex 和 Amazon Bedrock 提前使用。作為擴大與 AWS 合作的一部分，OpenAI 將為關鍵服務產業的網路安全專案提供總額最高 2,500 萬美元的 AWS 雲端服務額度。

telegram · zaihuapd · 12月2日 02:10

**「背景」** OpenAI 表示，摩根大通已透過 Amazon Bedrock 使用其 Cyber 模型進行紅隊演練與滲透測試。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/openai-aws-reinvent-2026/">OpenAI and AWS expand partnership at re:Invent | OpenAI</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#cybersecurity`, `#AI models`, `#AWS`

---

<a id="item-tech-news-6"></a>
### [Outlook 中斷近一天，微軟預估商業雲營收增速受影響](https://www.cnbc.com/2026/12/01/microsoft-outlook-outage-revenue-impact.html) ⭐️ 7.0/10

微軟商業業務執行長阿爾托夫表示，11 月 Outlook 中斷近一天，預計將使 Microsoft 365 商業雲業務的營收年增率降低 1 至 2 個百分點。CNBC 估計，相關營收損失可能接近 5 億美元，並非微軟公佈的確定金額。阿爾托夫指出，歐洲和亞洲使用者受影響較重，微軟將依服務等級協議承擔相應代價。

telegram · zaihuapd · 12月2日 07:30

**「背景」** Horizon 的 11 月 14 日日報曾報導，Outlook、Teams 和 Copilot 中斷超過 12 小時，微軟當時將問題歸因於伺服器，並表示未發現惡意活動。微軟如今進一步說明瞭預期的營收增速影響。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.reuters.com/technology/microsoft-365-outlook-down-thousands-us-users-downdetector-shows-2026-11-12/">2026-11-14 — Microsoft 365 outage disrupts Outlook, Teams and Copilot</a></li>

</ul>
</details>

**標籤**: `#Outlook`, `#Microsoft 365`, `#服務中斷`, `#雲服務可靠性`, `#科技行業`

---

<a id="item-tech-news-7"></a>
### [中科院空天院實驗達成 1 Tbps 雷射通訊下行速率](https://www.ithome.com/1/035/627.htm) ⭐️ 7.0/10

中國科學院空天資訊創新研究院與多家單位在中國遙感衛星地面站密雲站完成雷射通訊實驗，最高下行速率達 1 Tbps；研究團隊稱這重新整理了中國國內雷射通訊速率紀錄。團隊表示，實驗在大氣湍流較強的條件下，達成小時級穩定零誤碼通訊，傳輸效率穩定在 95% 以上，未來可用於遙感衛星和 6G 衛星網路。來源未說明傳輸距離及詳細實驗配置。

telegram · zaihuapd · 12月2日 10:40

**「技術背景」** 雷射通訊利用光束傳輸資料；光束穿越大氣時，大氣湍流可能影響訊號接收與傳輸穩定性。

**標籤**: `#laser communications`, `#satellite networks`, `#optical wireless`, `#6G`

---

<a id="item-tech-news-8"></a>
### [小米發布多視角生成與編輯模型 Xiaomi-Robotics-U1](https://card.weibo.com/article/m/show/id/2309405371737000247323) ⭐️ 7.0/10

小米發布具身智慧模型 Xiaomi-Robotics-U1，在單一模型中支援多視角生成，以及遷移、替換、新增、移除和移動五類編輯操作。小米表示，在自建評測集中，該模型的總分、指令遵循和多視角一致性得分均為最高。小米另稱，每項任務僅使用 1 至 8 小時真實示範時，以編輯資料訓練的 Xiaomi-Robotics-1 在未見環境中的五項任務平均成功率由 11.1% 升至 82.2%；這些結果尚缺評測細節及獨立驗證。

telegram · zaihuapd · 12月2日 11:42

**「背景」** 多視角資料從不同角度呈現同一場景；編輯這類資料時，需要保持物件在各視角中的位置與外觀一致，才能產生相互對應的訓練資料。

**標籤**: `#具身智慧`, `#機器人學習`, `#多視角生成`, `#資料增強`

---

<a id="item-tech-news-9"></a>
### [程式碼生成插圖的可編輯性與視覺品質之爭](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) ⭐️ 6.0/10

Simon Willison 主張，AI 以程式碼產生的插圖等設計素材可以後續編輯，因此可能比影像模型產生的圖片更實用。他在討論中表示，Claude 已能透過程式碼製作部分企業客戶需要的視覺素材；但現有資料未提供技術實作細節或系統性的品質比較。

hackernews · gmays · 12月2日 01:56 · [社群討論](https://news.ycombinator.com/item?id=50724017)

**「背景」** Claude 等語言模型可以透過產生程式碼來製作視覺素材。這類素材的程式碼或引數可供後續修改，而直接由影像模型生成的圖片不一定保留這種可編輯結構。

**「社群討論」** 一名自述正在開發影像模型設計工具的留言者認同成果可編輯，但質疑插圖的視覺品質。另一名留言者則認為，讓語言模型為 Blender 或 FreeCAD 產生可調引數的程式碼，對 3D 設計尤其實用。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/">Code - driven AI illustrations are more useful than images from...</a></li>

</ul>
</details>

**標籤**: `#generative-ai`, `#design-tools`, `#code-generation`, `#image-generation`

---

<a id="item-tech-news-10"></a>
### [尋找 ISP 路由器憑證，引發自備裝置討論](https://xetera.dev/article/finding-your-isp-routers-credentials) ⭐️ 6.0/10

一篇關於尋找網際網路服務供應商（ISP）路由器憑證的文章，引發讀者討論如何改用自己的網路裝置。由於未提供文章內容，目前無法確認其具體方法、適用裝置或限制。

hackernews · 8organicbits · 12月2日 00:08 · [社群討論](https://news.ycombinator.com/item?id=50723105)

**「背景」** PPPoE 是透過乙太網路建立連線的協定，部分網路服務業者（ISP）會使用帳號和密碼驗證連線。若業者不提供這組憑證，使用者更換自備路由器時可能無法直接設定網路連線。

**「社群討論」** 一位讀者表示，他的 ISP 鼓勵使用者自備路由器；另一位讀者則提到，GPON 使用者可考慮能插入自有路由器 SFP（+）埠的可程式化 ONT 棒。另有讀者指出，部分 FRITZ\!Box 內建封包擷取功能，可能有助於找回無法從介面取得的 ISP 憑證。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://xetera.dev/article/finding-your-isp-routers-credentials">How to find your ISP username and password (PPPoE) | Xetera</a></li>

</ul>
</details>

**標籤**: `#networking`, `#routers`, `#ISP`, `#network-hardware`

---