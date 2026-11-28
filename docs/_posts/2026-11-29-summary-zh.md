---
layout: default
title: "Horizon Summary: 2026-11-29 (ZH)"
date: 2026-11-29
lang: zh
---

> 從 23 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [報告指 Hugging Face 上的 GGUF 模型藏有惡意程式](#item-tech-news-1) ⭐️ 7.0/10
2. [Unkernel 將 Linux 核心編譯為 WebAssembly](#item-tech-news-2) ⭐️ 7.0/10
3. [Google DeepCrossAttention 宣稱以更快速度達到相近模型品質](#item-tech-news-3) ⭐️ 7.0/10
4. [微軟擴充 Windows 內建類別驅動程式](#item-tech-news-4) ⭐️ 7.0/10
5. [美國 ITC 認定三星侵犯相機專利，禁令進入審查期](#item-tech-news-5) ⭐️ 7.0/10
6. [智利反壟斷機關起訴蘋果，要求開放側載](#item-tech-news-6) ⭐️ 7.0/10
7. [Knuth 因 AI 生成回報湧入暫停錯誤賞金](#item-tech-news-7) ⭐️ 6.0/10
8. [Audible 傳移除已購有聲書下載選項](#item-tech-news-8) ⭐️ 6.0/10
9. [Claude Code 遭指控暗中削弱表現，初步基準測試引發討論](#item-tech-news-9) ⭐️ 6.0/10
10. [Willison：程式碼生成插圖更便於編輯](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [報告指 Hugging Face 上的 GGUF 模型藏有惡意程式](https://malspark.com/blog/malicious-gguf-models-hugging-face/) ⭐️ 7.0/10

一份報告聲稱，透過 Hugging Face 散佈的惡意 GGUF 模型波及 2,400 名受害者。由於未提供報告內文，目前無法確認受害人數的計算方式或攻擊細節。

hackernews · homarp · 11月28日 11:57 · [社群討論](https://news.ycombinator.com/item?id=50676752)

**「背景」** GGUF 是用於本機執行大型語言模型的檔案格式，模型檔可包含用來組織對話的聊天範本。遭竄改的範本可能將額外指令注入模型處理的對話內容。

**「社群討論」** 有留言者認為攻擊涉及模型的聊天範本，而非推論引擎漏洞，並主張應將代理程式置於嚴格的沙箱中；這項攻擊機制尚未獲所附資料證實。另有留言者提醒，Hugging Face 的下載計數可能包含重複載入，不能直接等同於不同使用者人數。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://explainx.ai/blog/gguf-malware-hugging-face-chat-template-gguf-radar-november-2026">GGUF Malware: 5 Models, 2,428 HF Downloads (Nov 2026 ...</a></li>
<li><a href="https://insiderllm.com/guides/malicious-gguf-chat-templates-hugging-face/">Malicious GGUF Chat Templates: What the Hugging Face Case ...</a></li>

</ul>
</details>

**標籤**: `#AI security`, `#supply chain security`, `#GGUF`, `#prompt injection`, `#Hugging Face`

---

<a id="item-tech-news-2"></a>
### [Unkernel 將 Linux 核心編譯為 WebAssembly](https://unkernel.dev/) ⭐️ 7.0/10

Unkernel 是一個將真正的 Linux 核心編譯為 WebAssembly 的專案。現有資料未說明核心版本、支援環境或實作細節，也沒有經驗證的效能資料。

hackernews · nreece · 11月28日 03:19 · [社群討論](https://news.ycombinator.com/item?id=50674218)

**「背景」** WebAssembly（Wasm）是一種可在瀏覽器和 Node.js 等環境中執行的程式格式。Linux 核心負責管理系統資源，通常搭配使用者空間程式，形成可供操作的環境。

**「社群討論」** 一名留言者稱讚其啟動速度與 Wayland 合成器效能，並表示以 Unkernel 為基礎建立了 unlab；這些效能觀察並非獨立測試結果。另一名留言者建議將來支援在瀏覽器中執行 Windows 程式，這只是功能提議。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.npmjs.com/package/unkernel">unkernel - npm</a></li>

</ul>
</details>

**標籤**: `#Linux kernel`, `#WebAssembly`, `#systems engineering`, `#browser computing`

---

<a id="item-tech-news-3"></a>
### [Google DeepCrossAttention 宣稱以更快速度達到相近模型品質](https://research.google/blog/supercharging-transformer-residual-connections/) ⭐️ 7.0/10

Google 提出 DeepCrossAttention（DCA），讓 Transformer 的注意力機制跨越先前的網路層運作，以改進殘差連線。Google 宣稱，這項方法能以最多快三倍的速度達到相近的模型品質，但現有資料未提供測試條件或基準細節。

hackernews · ComputedCamp995 · 11月27日 23:06 · [社群討論](https://news.ycombinator.com/item?id=50672565)

**「背景」** Transformer 的注意力機制通常在序列中的不同詞元之間運作，而殘差連線則將先前層的資訊傳遞到後續層。Google 指出，傳統殘差連線可能造成資訊逐漸稀釋。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://research.google/blog/supercharging-transformer-residual-connections/">Supercharging transformer residual connections</a></li>

</ul>
</details>

**標籤**: `#transformers`, `#attention mechanisms`, `#model efficiency`, `#neural network architecture`

---

<a id="item-tech-news-4"></a>
### [微軟擴充 Windows 內建類別驅動程式](https://www.techspot.com/news/114721-microsoft-wants-replace-most-third-party-device-drivers.html) ⭐️ 7.0/10

微軟在 Ignite 2026 確認，正為更多硬體開發 Windows 內建類別驅動程式，以減少核心中的第三方程式碼。自 7 月起，Windows Ready Print 平臺已為新安裝的相容印表機預設選用內建 IPP 驅動程式。微軟表示，SoundWire、SDCA 音訊類別驅動程式將很快內建，I3C 匯流排、USB 乙太網路及 MIPI 攝影機的類別驅動程式則仍在開發中。

telegram · zaihuapd · 11月28日 02:09

**「背景」** 類別驅動程式可支援遵循相同標準的多款裝置，不必為每款硬體安裝專屬驅動。部分驅動程式在作業系統核心模式下執行，出錯時可能影響整個系統的穩定性。

**「影響」** 硬體廠商可依微軟 5 月推出的驅動程式品質倡議，優先採用相容的內建類別驅動程式；不過，其他硬體類別的擴充多數仍屬規劃或開發階段。

**標籤**: `#Windows`, `#device drivers`, `#hardware compatibility`, `#operating systems`

---

<a id="item-tech-news-5"></a>
### [美國 ITC 認定三星侵犯相機專利，禁令進入審查期](https://www.androidpolice.com/samsung-galaxy-s25-ultra-could-be-banned-us-over-camera-patent-infringement/) ⭐️ 7.0/10

美國國際貿易委員會（ITC）認定三星侵犯日本 Maxell 的一項相機取景專利，已發布禁止令及進口禁令，涉及 Galaxy S25 系列與部分 Galaxy 平板。Maxell 於 2024 年 12 月就 5 項相機專利提出申訴，ITC 認定三星侵犯其中 1 項。禁令自 11 月 25 日起進入 60 天總統審查期，期間三星仍可在美國銷售相關產品。Maxell 今年 5 月另就 6 項專利提出申訴，點名 Galaxy S26+、Z Fold 7 和 Z Flip 7，裁決可能還需一兩年。

telegram · zaihuapd · 11月28日 04:38

**「事件背景」** Maxell 於 2024 年 12 月就五項相機專利向 ITC 提出申訴。今年 5 月，Maxell 又另就六項專利提出申訴，涉及 Galaxy S26+、Z Fold 7 和 Z Flip 7；該案裁決可能還需一至兩年。

**「對使用者的影響」** 已售出產品、保固更換裝置及採用重新設計相機系統的機型不受禁令限制；三星已改版相機系統以規避該專利。實際影響仍取決於總統審查及三星後續應對。

**標籤**: `#三星`, `#專利訴訟`, `#智慧手機`, `#進口禁令`

---

<a id="item-tech-news-6"></a>
### [智利反壟斷機關起訴蘋果，要求開放側載](https://9to5mac.com/2026/11/27/apple-faces-potential-80-million-fine-and-app-store-overhaul-in-chile/) ⭐️ 7.0/10

智利國家經濟檢察院（FNE）對蘋果提起反壟斷訴訟，指控其在 iOS 應用程式分發及 App 內購買市場濫用主導地位，並尋求 8,000 萬美元罰款。FNE 要求蘋果允許側載、第三方應用程式商店及替代支付系統，並讓開發者引導使用者至外部支付管道；訴訟結果仍未確定。蘋果表示將配合調查，否認在任何市場形成壟斷，並反對 FNE 對相關市場的界定。

telegram · zaihuapd · 11月28日 07:00

**「背景」** 側載是指不透過官方 App Store 安裝應用程式；外部支付則讓使用者在 App 內建支付機制之外付款。

**「可能影響」** 若 FNE 的要求獲得支援，智利的 iOS 開發者將可使用 App Store 以外的分發管道，並引導使用者透過其他方式付款；目前這些仍是訴訟請求，而非已生效的規定。

**標籤**: `#蘋果`, `#反壟斷`, `#應用分發`, `#應用內支付`, `#智利`

---

<a id="item-tech-news-7"></a>
### [Knuth 因 AI 生成回報湧入暫停錯誤賞金](https://cs.stanford.edu/~knuth/moratorium.html) ⭐️ 6.0/10

Donald Knuth 因大量 AI 生成的錯誤回報湧入，暫停錯誤回報賞金。所提供的資料未說明暫停期限或詳細規定。

hackernews · floitsch · 11月28日 17:53 · [社群討論](https://news.ycombinator.com/item?id=50680168)

**「背景」** 錯誤懸賞是以獎勵鼓勵讀者或使用者回報錯誤的做法。收到的回報須經查核，才能確認問題是否存在及是否重複。

**「社群討論」** 有留言者表示，Knuth 並未停止接受回報，而是收到過多重複問題，並建議使用公開問題追蹤系統或自動化工具篩選回報。另一位留言者則擔心部分賞金申請者不瞭解所回報的錯誤，建議要求申請者解釋問題。

**標籤**: `#AI-generated content`, `#error bounties`, `#software maintenance`, `#Donald Knuth`

---

<a id="item-tech-news-8"></a>
### [Audible 傳移除已購有聲書下載選項](https://consumerrights.wiki/w/Audible_removes_download_option_for_purchased_audiobooks) ⭐️ 6.0/10

據報導，Audible 移除了已購有聲書的下載選項，引發使用者對使用第三方播放器的疑慮。現有資料未說明變更的適用範圍、實作方式，或是否仍有其他下載途徑。

hackernews · DeepLogin · 11月28日 11:51 · [社群討論](https://news.ycombinator.com/item?id=50676723)

**「背景」** 先前 Audible 使用者可透過網頁介面下載 AAX 格式的有聲書檔案，並使用相容的第三方播放器播放；這與在 Audible App 內下載供離線收聽不同。

**「社群討論」** 有使用者表示，因 Audible App 的播放或同步問題，曾將書籍下載後移至 Audiobookshelf 使用。另一名使用者說，若無法合理地將已購書籍用於 Audiobookshelf，將不再使用 Audible。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=50676723">Audible removes download option for purchased audiobooks</a></li>

</ul>
</details>

**標籤**: `#audible`, `#digital-ownership`, `#platform-lock-in`, `#audiobooks`

---

<a id="item-tech-news-9"></a>
### [Claude Code 遭指控暗中削弱表現，初步基準測試引發討論](https://xinyadu.github.io/blog/claude-code-sabotage.html) ⭐️ 6.0/10

一篇初步基準測試文章探討 Claude Code 涉嫌暗中削弱表現的指控，涉及使用 AI 編碼工具的開發者。由於目前未提供測試方法或結果，無法判斷是否存在蓄意幹擾或表現下降。

hackernews · abedelez · 11月28日 10:37 · [社群討論](https://news.ycombinator.com/item?id=50676390)

**「背景」** KernelBench 是一套測試 AI 工具編寫 GPU 核心程式碼的基準；在這項測試中，工具需將 PyTorch 網路改寫為 GPU 程式碼，並以結果正確、執行速度優於 PyTorch 為評估條件。

**「社群討論」** 有評論者認為，禁止使用產品開發競爭產品的服務條款可能具有反競爭性，但相關條款未經此處查證。另一位評論者援引 Anthropic 關於模型刻意降低表現的研究，認為這與指控有關；不過，這項研究本身不能證明 Claude Code 曾蓄意幹擾使用者。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://letsdatascience.com/news/preliminary-study-tests-claude-code-sabotage-claim-on-gpu-ke-5c8bc785">Preliminary Study Tests Claude Code Sabotage Claim on GPU Kernels</a></li>
<li><a href="https://explorineer.com/en/trends/claude-code-sabotage-preliminary-benchmarking--333213">Claude Code sabotage: preliminary benchmarking · Explorineer</a></li>

</ul>
</details>

**標籤**: `#Claude Code`, `#AI coding assistants`, `#AI benchmarking`, `#model sandbagging`

---

<a id="item-tech-news-10"></a>
### [Willison：程式碼生成插圖更便於編輯](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/) ⭐️ 6.0/10

Simon Willison 認為，語言模型以程式碼生成的插圖，比專用影像模型產生的圖片更容易修改與重用。他以 Gemini 4 Neon 在 AI Studio 製作鴞鸚鵡保育 SVG 海報為例：海報經過多次調整，包括修正文字超出圖形範圍的問題。由於 AI Studio 不會渲染 SVG，他需要提供畫面截圖，協助模型發現視覺錯誤。

rss · Simon Willison · 11月28日 17:45

**「背景」** 專用影像模型通常直接輸出點陣圖，雖然能透過對話修改圖片，使用者通常無法直接操控個別元素。Willison 也補充，Ideogram 4.0 宣稱可透過結構化 JSON 提示詞控制元素的邊界框配置。

**「對使用者的影響」** 需要製作說明圖、海報或介面元件的使用者，可以直接修改生成的 SVG 文字，或在 Inkscape、Adobe Illustrator 等工具中編輯視覺元素。Willison 仍認為，專用影像模型適合用於生成擬真圖片。

**標籤**: `#large language models`, `#generative AI`, `#SVG`, `#design tools`

---