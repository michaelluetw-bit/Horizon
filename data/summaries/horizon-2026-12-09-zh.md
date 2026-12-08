# Horizon 每日快遞 - 2026-12-09

> 從 33 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [vLLM 0.35.0 擴充模型支援並更新執行環境](#item-tech-news-1) ⭐️ 8.0/10
2. [Anthropic 試驗：Claude Code 使用者新啟動的研究專案多 14%](#item-tech-news-2) ⭐️ 8.0/10
3. [Nano Banana 3 支援物件編輯與自訂風格](#item-tech-news-3) ⭐️ 7.0/10
4. [Cloudflare R2 標準儲存費率將於 2027 年調漲](#item-tech-news-4) ⭐️ 7.0/10
5. [HashiCorp 發布 CI 系統安全更新](#item-tech-news-5) ⭐️ 7.0/10
6. [Transcribe 2 網頁應用程式實現即時轉錄](#item-tech-news-6) ⭐️ 7.0/10
7. [Apple 說明 iPhone 分期付款限制模式](#item-tech-news-7) ⭐️ 7.0/10
8. [英國將限制 16 歲以下兒童使用主要社群媒體](#item-tech-news-8) ⭐️ 7.0/10
9. [微軟推出基於千問 3.5 的 Sico-GUI 安卓操作模型](#item-tech-news-9) ⭐️ 7.0/10
10. [中國據報批准對美出口不足 1 噸鎵](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [vLLM 0.35.0 擴充模型支援並更新執行環境](https://github.com/vllm-project/vllm/releases/tag/v0.35.0) ⭐️ 8.0/10

vLLM 0.35.0 已發布，新增 Kimi K3.1 Pro、騰訊 HY4 與 HY4 Flash、Thinking Machines Inkling 2 等模型支援，其中 HY4 支援多模態推論。所有正式版 Docker 映像檔預設從 Python 3.12 升至 3.14；預設 CUDA 建置升至 13.2.1，ROCm 映像檔與套件升至 10.1。此版本也加入 DSpine 推測解碼與 \`/health\_generate\` 就緒檢查端點，並修補包括驗證中介軟體繞過在內的安全問題。

github · khluu · 12月8日 11:07

**「背景」** vLLM 是用於部署及提供大型語言模型推論服務的引擎。推測解碼會先產生候選詞元，再由目標模型驗證，以減少逐一生成詞元所需的計算步驟。

**「升級注意事項」** 部署者升級前應檢查 Python、CUDA 或 ROCm 相依套件的相容性，並確認是否依賴已移除的 Mamba1 模型、\`lm-format-enforcer\` 後端或其他舊功能。舊版 \`grpc\_server\`、\`api\_server\`、\`run\_batch\` 與 TorchAO 量化後端也已標記棄用，預定於 0.37.0 移除。

**標籤**: `#vLLM`, `#LLM inference`, `#model serving`, `#GPU acceleration`, `#speculative decoding`

---

<a id="item-tech-news-2"></a>
### [Anthropic 試驗：Claude Code 使用者新啟動的研究專案多 14%](https://www.anthropic.com/research/social-science-rct) ⭐️ 8.0/10

Anthropic 公佈一項隨機對照試驗：自 3 月起，公司向 400 名此前未使用過程式碼代理的社會科學研究者免費提供兩個月的 Claude Code。六個月後，獲提供工具的研究者新啟動的實證研究專案比對照組多 14%，但提交或公開的論文數量沒有顯著增加，論文品質評分也與對照組相當。免費期結束後，獲提供工具的研究者中有 31% 付費訂閱 Claude Max，對照組則為 14%；研究者指出，資料取得與寫作才是主要瓶頸。

telegram · zaihuapd · 12月8日 05:07

**「背景」** Claude Code 是協助使用者撰寫與修改程式碼的 AI 程式設計智慧體。實證社會科學研究除了程式分析，通常還需要取得資料並撰寫論文。

**標籤**: `#Claude Code`, `#randomized controlled trials`, `#AI coding agents`, `#research productivity`

---

<a id="item-tech-news-3"></a>
### [Nano Banana 3 支援物件編輯與自訂風格](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 7.0/10

Google 推出影象生成模型 Nano Banana 3，開始在全球 Gemini 應用程式、Google 搜尋等產品中推送。新版支援編輯圖片中的單一物件、以十六進位色碼改色、指定字型、透明背景及自訂風格；Google AI Pro 和 Ultra 訂閱使用者也可在 Google Pics、Docs、Slides 和 Drive 中使用。Google 表示，多輪編輯一致性、主體一致性和文字渲染有所改善，但來源未提供獨立基準測試。

hackernews · ollin · 12月8日 17:03 · [社群討論](https://news.ycombinator.com/item?id=50810966)

**「背景」** Horizon 的 10 月 7 日日報曾報導，前代 Nano Banana 2.1 支援影象編輯、海報文字渲染及最高 4K 影象輸出。Google 表示，新版進一步改善文字渲染，並支援單獨編輯圖中物件，同時保留場景的其他部分。

**「社群討論」** 一名使用者表示，他產生的車輛交錯匯入示意圖比先前模型的結果合理，但他只是推測 Gemini 使用了 Nano Banana 3。另有使用者偏好讓 AI 產生 Blender、SVG 或 JavaScript 程式碼來製圖，理由是成果與程式碼更容易重現。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/">Introducing Nano Banana 3</a></li>
<li><a href="https://deepmind.google/models/model-cards/nano-banana-2-1/">2026-10-07 — Google DeepMind 釋出 Nano Banana 2.1 影象模型</a></li>

</ul>
</details>

**標籤**: `#image generation`, `#generative AI`, `#Google`, `#model releases`

---

<a id="item-tech-news-4"></a>
### [Cloudflare R2 標準儲存費率將於 2027 年調漲](https://developers.cloudflare.com/changelog/post/2026-12-08-r2-pricing-update/) ⭐️ 7.0/10

Cloudflare 將把 R2 標準儲存價格從每 GB 每月 0.015 美元調至 0.0185 美元，漲幅約 23%。2027 年 1 月 1 日起新訂閱或重新訂閱的隨用隨付使用者將適用新價，此前訂閱的使用者可沿用原價至 2027 年 3 月 15 日。Cloudflare 表示，調價是因全球硬體成本上漲，以便繼續免收出口流量費；R2 其他費率不變。

hackernews · esnard · 12月8日 15:11 · [社群討論](https://news.ycombinator.com/item?id=50809372)

**「背景」** R2 是物件儲存服務；儲存資料的費用與資料傳出時可能產生的出口流量費是不同的計費專案。

**「使用者影響」** 使用 R2 標準儲存的隨用隨付使用者需要依新費率調整儲存預算，並留意適用日期；出口流量仍不收費。

**「社群討論」** 一位留言者認為，漲幅對多數使用情境的影響可能有限，因為 R2 的免出口流量費與 Cloudflare CDN 整合仍具吸引力；若主要考量儲存價格，則可比較其他供應商。

**標籤**: `#Cloudflare R2`, `#object storage`, `#cloud pricing`, `#cloud infrastructure`

---

<a id="item-tech-news-5"></a>
### [HashiCorp 發布 CI 系統安全更新](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844) ⭐️ 7.0/10

HashiCorp 發布了一則關於其持續整合（CI）系統的安全更新。現有資料未提供更新內容，因此無法確認事件範圍、受影響產品或使用者需要採取的措施。

hackernews · Arqu · 12月8日 12:57 · [社群討論](https://news.ycombinator.com/item?id=50807594)

**「背景」** 持續整合（CI）系統用於自動化軟體建置與測試；發布簽章則可協助使用者驗證軟體的來源與完整性。

**「社群討論」** Gigasheet 的一名留言者表示，該公司在感恩節期間遭到攻擊，並稱觀察到部分相同的入侵指標，包括網域 euploading\[.\]com 和兩個 IP 位址。這項關聯是留言者的說法，現有資料未加以驗證。

**標籤**: `#HashiCorp`, `#CI security`, `#Software supply chain`, `#Incident response`

---

<a id="item-tech-news-6"></a>
### [Transcribe 2 網頁應用程式實現即時轉錄](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 7.0/10

Cohere 推出 Transcribe 2 語音轉文字模型，包含 4.32GB 的完整模型與 933MB 的 Nano 模型，兩者皆採 Apache 2.0 授權。Simon Willison 在 Claude Opus 5.5 協助下建立網頁應用程式，可上傳音訊或使用麥克風，透過任一模型或同時透過兩個模型進行轉錄。模型本身不直接支援即時轉錄；應用程式藉由偵測短暫停頓，反覆處理逐漸增長、最長 20 秒的音訊片段來顯示結果。

rss · Simon Willison · 12月7日 21:46

**「背景」** 語音辨識模型將音訊轉成文字，但 Transcribe 2 模型本身不直接支援即時轉錄。若要邊說話邊顯示結果，應用程式需反覆處理逐漸增長的音訊片段，因此先前辨識出的文字可能隨後修正。

**「使用影響」** 使用者可以邊說話邊檢視轉錄，但隨著更多語音提供上下文，畫面上先前顯示的文字可能會被修正。

**標籤**: `#speech-to-text`, `#open-source models`, `#live transcription`, `#Cohere`

---

<a id="item-tech-news-7"></a>
### [Apple 說明 iPhone 分期付款限制模式](https://support.apple.com/en-us/127036) ⭐️ 7.0/10

Apple 支援檔案說明，在南非參與計畫的經銷商處，iPhone 15 及更新機型可透過 Managed Financing 分期購買，裝置會在設定前納入貸款方的分期計畫，且須使用 iOS 27.2 或以上版本。若逾期未還款，貸款方可將手機置入限制模式，僅保留電話、訊息、設定、App Store 和錢包等應用程式。合約結束前若抹除手機，重新啟用時須輸入貸款方提供的六位數一次性密碼。

telegram · zaihuapd · 12月8日 02:47

**「背景」** Managed Financing 是將 iPhone 納入貸款方分期計畫的購機方式；裝置在設定前就已加入該計畫，設定時需要連線 Wi-Fi。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://support.apple.com/en-us/127036">Buy a new iPhone with Managed Financing - Apple Support</a></li>

</ul>
</details>

**標籤**: `#蘋果`, `#iPhone`, `#裝置管理`, `#消費金融`, `#南非`

---

<a id="item-tech-news-8"></a>
### [英國將限制 16 歲以下兒童使用主要社群媒體](https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027) ⭐️ 7.0/10

英國政府宣佈，自 2027 年 5 月 26 日起限制 16 歲以下兒童使用主要社群媒體，包括 YouTube、X、Facebook、Instagram、TikTok 和 Snapchat。受管平臺須採用「高度有效」的年齡驗證措施，違規最高可處全球營業額 10% 的罰款；英國通訊管理局將於 2027 年 5 月 7 日公佈最終受管平臺名單。即時通訊、網路遊戲及音樂串流等服務獲豁免。

telegram · zaihuapd · 12月8日 05:43

**「背景」** 年齡核驗是平臺確認使用者是否達到服務年齡門檻的程式。這項政策針對社群媒體帳號，即時通訊、網路遊戲及音樂串流等服務則獲豁免。

**「影響」** 受管平臺須在政策生效時實施年齡驗證，以限制 16 歲以下使用者存取服務；實際適用的平臺仍須以最終名單為準。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.gov.uk/government/news/childhood-first-government-raises-social-media-age-to-16-from-may-2027">Childhood first : Government raises social media age to 16 from May ...</a></li>

</ul>
</details>

**標籤**: `#社交媒體`, `#年齡核驗`, `#英國監管`, `#平臺合規`

---

<a id="item-tech-news-9"></a>
### [微軟推出基於千問 3.5 的 Sico-GUI 安卓操作模型](https://www.ithome.com/1/038/385.htm) ⭐️ 7.0/10

據報導，微軟推出基於阿里千問 3.5 的本地 AI 模型 Sico-GUI，可透過螢幕截圖辨識介面，依指令點選、滑動或輸入，操作安卓應用程式。模型共有四種規格，引數量從 8 億到 90 億；在 AndroidWorld 的 116 項任務測試中，最大模型完成率為 61.5%，最小模型為 29%，實際效果仍待獨立驗證。四款模型以 MIT 授權在 Hugging Face 免費提供下載，但要在實體手機上執行仍需額外設定。

telegram · zaihuapd · 12月8日 06:05

**「背景」** GUI 智慧代理以應用程式的圖形介面作為操作物件，不必完全依賴應用程式提供的 API。AndroidWorld 則是用來評估代理執行 Android 應用程式任務表現的基準。

**標籤**: `#本地 AI`, `#GUI 智慧體`, `#安卓`, `#開源模型`, `#千問`

---

<a id="item-tech-news-10"></a>
### [中國據報批准對美出口不足 1 噸鎵](https://www.reuters.com/world/china/china-approves-first-us-gallium-shipment-since-2023-sources-say-2026-12-08/) ⭐️ 7.0/10

路透社引述三名知情人士報導，中國已批准自 2023 年實施出口管制以來首批對美鎵出口；其中兩人表示，這批貨不足 1 公噸，約在上月川習深圳會晤前後獲批。中國在 2024 年 12 月實際禁止對美出口鎵，並於 2025 年 11 月暫停禁令，但出口資料顯示，自 2023 年 6 月以來沒有鎵金屬運往美國。目前尚不清楚是否有其他批次獲批，中國商務部未回應置評請求。

telegram · zaihuapd · 12月8日 13:42

**「背景」** 中國於 2023 年實施鎵出口管制，並在 2024 年 12 月實際禁止對美出口鎵；該禁令於 2025 年 11 月暫停。路透社指出，出口資料顯示，自 2023 年 6 月以來沒有鎵金屬從中國運往美國。

**標籤**: `#gallium`, `#semiconductor supply chain`, `#export controls`, `#US-China trade`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d09","frontiers":{"GitHub":"2026\u002d12\u002d08T20:31:23+00:00","Hacker News":"2026\u002d12\u002d08T20:31:23+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d08T20:31:23+00:00","RSS/Simon Willison":"2026\u002d12\u002d08T20:31:23+00:00","Telegram":"2026\u002d12\u002d08T20:31:23+00:00"},"recent":{"03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","06f0b5e1656dc94646ff3f7c12c4b67371758c6592e35f92be3eb89c188c0481":"2026\u002d12\u002d08T20:31:23+00:00","0b4cd0ca1e493d4083ed8c123d0a59dd6434056877f4df96346217c3b1d288be":"2026\u002d12\u002d08T20:31:23+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1f14e55da45bb6b4690c0f66a3c613f176b23be4b466de02e64e18d0b1481ccc":"2026\u002d12\u002d08T20:31:23+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3cf69ffa9cf08473186710b17aa4c0464f77835f3d5424d0319540d02ba89048":"2026\u002d12\u002d08T20:31:23+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","47259cd067e598e601d8d26bee85f0c63fb600fc3d0b2f293d1ba6a82834114f":"2026\u002d12\u002d08T20:31:23+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","52cbac0a199b29e47201f505e07f2b49f6448987bbf598a9007e330300c5789f":"2026\u002d12\u002d08T20:31:23+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5b733ad4be815b32dd637caca9551894ccbd380b2d5ad1acb8740324d51dbad4":"2026\u002d12\u002d08T20:31:23+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","5e46c5dcef33a94ba565e8f5881e88b0cda5319f054257703d7682cb96ea39ba":"2026\u002d12\u002d08T20:31:23+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7a806a3265d1ab8c698be28a6b2e8b3f056494b210a4fb967fb254ce89173c47":"2026\u002d12\u002d08T20:31:23+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8189c0b90e0159e5c5302d0a808dac966060370a2a10dafd83d4054cea027243":"2026\u002d12\u002d08T20:31:23+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9d572df658b6fd53ff706b281cd88aa970bc3b98ba02499a36e78a3b3d175fa1":"2026\u002d12\u002d08T20:31:23+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","a6f61dcfd2d3825b627159302e139aafd187c2a707343eadad98398d63102843":"2026\u002d12\u002d08T20:31:23+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c0248ee43daebb203ee736656eb4437df93d2db38574814bb025ef9b3b7bd3fa":"2026\u002d12\u002d08T20:31:23+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cc3eff7f859bfee4709b7e891790222c6ebbac8715c8effc09865e74981120fa":"2026\u002d12\u002d08T20:31:23+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d4f61875a7a83a32f0ed2b9984c658ef7c46042c8f24ba7099aafd2d167c3868":"2026\u002d12\u002d08T20:31:23+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","da480422c2ada585563988a08b77c67bce67bf3800c126364c4d80fd86fad23f":"2026\u002d12\u002d08T20:31:23+00:00","dce0dbd1148cc3a5bbd1b7449838bc670ea7621edc2f628e6d75ee80744a2f92":"2026\u002d12\u002d08T20:31:23+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ec98185a443f0480bf02553686be0b54b08bf86e4f993a1dc8e967224ba12b73":"2026\u002d12\u002d08T20:31:23+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00","fb598781b5d70f110d7109ff0589f7b1bf5c37188943cb6190a5a9a4ecf2b68d":"2026\u002d12\u002d08T20:31:23+00:00","fc9a902f53cf15fa64f92105463894c550c51abe782c6320589e794611fb9f9a":"2026\u002d12\u002d08T20:31:23+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","previous_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","retry_floor":"none","since":"2026\u002d12\u002d06T20:21:18+00:00","status":"success","until":"2026\u002d12\u002d08T20:31:23+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","previous_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","retry_floor":"none","since":"2026\u002d12\u002d07T20:21:26+00:00","status":"success","until":"2026\u002d12\u002d08T20:31:23+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","previous_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","retry_floor":"none","since":"2026\u002d12\u002d07T20:21:26+00:00","status":"empty","until":"2026\u002d12\u002d08T20:31:23+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d08T20:31:23+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","previous_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","retry_floor":"none","since":"2026\u002d12\u002d07T20:21:26+00:00","status":"success","until":"2026\u002d12\u002d08T20:31:23+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d08T20:31:23+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","previous_cutoff":"2026\u002d12\u002d07T20:31:26+00:00","retry_floor":"none","since":"2026\u002d12\u002d07T20:21:26+00:00","status":"success","until":"2026\u002d12\u002d08T20:31:23+00:00"}},"until":"2026\u002d12\u002d08T20:31:23+00:00"} -->
