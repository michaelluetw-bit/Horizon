---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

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