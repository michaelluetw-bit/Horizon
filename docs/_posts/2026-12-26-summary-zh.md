---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 從 39 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [vLLM v0.36.0 擴充模型與 KV 快取支援](#item-tech-news-1) ⭐️ 8.0/10
2. [ZeroTier 披露未授權存取，建議使用者重建網路](#item-tech-news-2) ⭐️ 8.0/10
3. [Debian anacron 發現可執行 root 載荷的後門](#item-tech-news-3) ⭐️ 8.0/10
4. [對中出口管制收緊，二手 NVIDIA AI 晶片積壓](#item-tech-news-4) ⭐️ 7.0/10
5. [高盛預測 AI 推升電腦與手機價格至 2027 年](#item-tech-news-5) ⭐️ 7.0/10
6. [日本數位廳兩項服務遭非法存取，約 30 萬人資料恐外洩](#item-tech-news-6) ⭐️ 7.0/10
7. [八家 AI 公司承諾年底前安排外部安全評估](#item-tech-news-7) ⭐️ 7.0/10
8. [Freenet 宣佈 1.0 版本](#item-tech-news-8) ⭐️ 6.0/10
9. [網友質疑 Claude 退出訓練資料能否用於建立 RL 環境](#item-tech-news-9) ⭐️ 6.0/10
10. [《The Grug Brained Developer》：以簡單開發對抗複雜性](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [vLLM v0.36.0 擴充模型與 KV 快取支援](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 8.0/10

vLLM v0.36.0 新增 Qwen4 MoE、Amazon-FMR Ergo、Molmo3 等模型支援，涵蓋 NVIDIA、AMD ROCm 與 Intel XPU 等平臺，但各模型支援的硬體配置不同。此版也加入 Hopper SM90 上透過 FlashAttention 4 執行的原生 FP8 KV 注意力，以及 NVFP4 KV 快取與新的注意力後端。Rust 前端新增 Anthropic \`/v1/messages\` 等 API；發布說明並宣稱，特定 NVIDIA 配置的推論效能有所提升。

github · khluu · 12月25日 10:21

**「背景」** KV 快取用來儲存模型推論時的注意力資料。Horizon 11 月 17 日的日報曾報導，vLLM 0.34.0 已在 CUDA 與 ROCm 上預設啟用可擴充 KV 快取；此版則進一步擴充快取格式及 XPU 支援。

**「使用影響」** 使用者可取得 CUDA 13.2、ROCm 10.1、CPU 與 XPU 的容器映像；Python wheel 的安裝來源則依平臺而異。使用 LoRA 的部署者也應注意，此版會在同時啟用 EPLB 與 LoRA 時立即報錯。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/vllm-project/vllm/releases/tag/v0.34.0">2026-11-17 — vLLM 0.34.0 adds models and changes cache defaults</a></li>

</ul>
</details>

**標籤**: `#vLLM`, `#LLM inference`, `#model support`, `#KV cache`, `#GPU acceleration`

---

<a id="item-tech-news-2"></a>
### [ZeroTier 披露未授權存取，建議使用者重建網路](https://status.zerotier.com/posts/details/PEAUZTB) ⭐️ 8.0/10

ZeroTier 表示，於 2026 年 12 月 21 日發現系統遭未授權存取，初步認定存取發生於 12 月 18 日至 22 日，涉及內部網路、資料庫及部分帳務資料，程式碼儲存庫也可能受影響。公司稱攻擊者可能接觸過託管控制器金鑰，但無法確認金鑰是否遭存取，也沒有證據顯示使用者網路設定曾遭竄改。

telegram · zaihuapd · 12月25日 04:13

**「背景」** 託管控制器金鑰與使用者網路設定的管理有關；ZeroTier 表示，若攻擊者取得該金鑰，可能藉此竄改網路設定。

**「使用者影響」** ZeroTier 建議使用者建立新網路並遷移裝置、重設多因素驗證，並留意帳戶異常。

**標籤**: `#ZeroTier`, `#安全事件`, `#網路安全`, `#身份認證`

---

<a id="item-tech-news-3"></a>
### [Debian anacron 發現可執行 root 載荷的後門](https://www.openwall.com/lists/oss-security/2026/12/24/12) ⭐️ 8.0/10

Google 安全團隊表示，Debian 的 anacron 2.3-46 至 2.3-53 版本遭植入後門，可讓攻擊者以 root 許可權執行特定的 4 KB 載荷。團隊稱已在本機驗證後門可用，並於 12 月 23 日通報 Debian；載荷內容及影響範圍仍不明。

telegram · zaihuapd · 12月25日 04:40

**「背景」** anacron 是用來排程定期工作的工具。Google 團隊稱，後門藏在一項錯誤修復程式碼中，自 2025 年 12 月起存在。

**「影響」** 使用者應檢查已安裝的 anacron 版本是否位於受影響範圍；NIST 資料也將 Ubuntu 26.10 的 2.3-50ubuntu1 列為受影響版本。現有資訊未說明修復版本。

**「社群討論」** 部分留言者質疑維護者接受大型修補程式前的審查是否足夠；另有留言者認為，程式碼中突兀的高熵字串可能可由一般靜態掃描工具偵測。這些是社群意見，並非對審查過程或偵測效果的獨立驗證。

<details><summary>參考連結</summary>
<ul>
<li>NVD-CVE-2026-159651 - NIST</li>

</ul>
</details>

**標籤**: `#Debian`, `#anacron`, `#supply-chain security`, `#backdoors`, `#Linux`

---

<a id="item-tech-news-4"></a>
### [對中出口管制收緊，二手 NVIDIA AI 晶片積壓](https://www.tomshardware.com/pc-components/gpus/nvidia-ai-chips-hit-glut-in-the-wake-of-fresh-us-government-restrictions-used-market-shocked-with-fewer-customers-to-buy-servers) ⭐️ 7.0/10

據報導，美國收緊對中國的 AI 晶片出口限制，國會本週透過新管制法案後，部分二手 NVIDIA 晶片出現積壓，轉售商無法合法出口手中的部分晶片。轉售平臺 GPU Mart 創辦人 Jack Duhamel 稱市場遭遇「供應衝擊」；報導未說明具體法規、晶片型號或積壓規模。機構投資人與退休基金持有以 GPU 為抵押品的數十億美元債務，但報導引述分析人士認為風險不會外溢；二手市場年交易額估計約為 10 億美元。

telegram · zaihuapd · 12月25日 02:17

**「背景」** 出口管制可能限制晶片銷往特定買家。Quartz 報導，部分原本供應給受限制買家的 NVIDIA 晶片訂單，正轉向二手市場。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://qz.com/nvidia-ai-chips-secondhand-glut-export-controls-122326">Export controls create a glut of secondhand Nvidia AI chips</a></li>

</ul>
</details>

**標籤**: `#AI 晶片`, `#出口管制`, `#英偉達`, `#二手 GPU 市場`, `#科技金融`

---

<a id="item-tech-news-5"></a>
### [高盛預測 AI 推升電腦與手機價格至 2027 年](https://www.businessinsider.com/goldman-sachs-ai-inflation-computers-smartphones-prices-2026-12) ⭐️ 7.0/10

高盛首席美國經濟學家 David Mericle 預測，AI 資料中心建設將持續推高消費電子產品價格。高盛預計，到 2027 年底，電腦和智慧型手機價格將分別上漲約 10% 和 5%，AI 相關成本也將使未來一年美國個人消費支出（PCE）通膨率額外增加約 0.15 個百分點。高盛預測，2028 年電腦價格可能回落最多 3%，但仍高於目前水準；手機價格則可能持平或小幅上漲。

telegram · zaihuapd · 12月25日 06:03

**「背景」** AI 資料中心對記憶體等關鍵零元件的需求增加，可能透過零元件成本傳導至消費電子產品。報導指出，記憶體價格在 2026 年上漲約 300%。

**標籤**: `#AI 基礎設施`, `#記憶體晶片`, `#消費電子`, `#硬體價格`

---

<a id="item-tech-news-6"></a>
### [日本數位廳兩項服務遭非法存取，約 30 萬人資料恐外洩](https://www.digital.go.jp/press/20261225_01) ⭐️ 7.0/10

日本數位廳表示，Mynaportal 電子申請系統及法人設立一站式服務遭外部非法存取，約 30 萬人的姓名、住址等資料可能外洩，其中約 9000 人的個人編號及約 1.1 萬人的帳戶號碼可能受影響。數位廳於 12 月 19 日發現異常並停用相關服務，爭取隔年 1 月儘早恢復；目前尚未確認二次損害，受影響人數仍可能隨調查改變。

telegram · zaihuapd · 12月25日 09:10

**「背景」** Mynaportal 電子申請系統與法人設立一站式服務，分別涉及線上申請及法人設立相關手續。

**標籤**: `#網路安全`, `#資料洩露`, `#電子政務`, `#日本數字廳`

---

<a id="item-tech-news-7"></a>
### [八家 AI 公司承諾年底前安排外部安全評估](https://www.siliconreport.com/trump-asked-frontier-model-forum-to-hire-lawyers-the-information-reports) ⭐️ 7.0/10

OpenAI、Google、Meta、NVIDIA 等八家 AI 開發商承諾，在 2026 年 12 月 31 日前安排外部機構評估各自的安全控制。前沿模型論壇發布的進度更新未為逾期設定罰則；這項由川普 9 月發起的安全協議屬自願性質。據 The Information 報導，川普政府也要求該論壇聘請外部律師協調合規事宜。

telegram · zaihuapd · 12月25日 16:00

**「背景」** Horizon 的 10 月 1 日日報曾報導，川普與六家科技公司簽署具道德約束力的 AI 安全協議，內容包括外部稽核與獨立董事會監督。另一則報導將年底期限描述為聘請外部安全稽核機構，而非完成評估。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.semafor.com/article/12/03/2026/trump-ai-task-force-sets-first-safety-control-deadlines-for-frontier-labs">Trump AI task force sets first safety control deadlines for ...</a></li>
<li><a href="https://www.zaobao.com.sg/news/world/story20260930-9758185">2026-10-01 — 特朗普與六大科技巨頭簽署 AI 安全協議</a></li>

</ul>
</details>

**標籤**: `#AI 安全`, `#外部評估`, `#AI 治理`, `#科技政策`

---

<a id="item-tech-news-8"></a>
### [Freenet 宣佈 1.0 版本](https://freenet.org/about/news/freenet-1-0/) ⭐️ 6.0/10

去中心化平臺 Freenet 宣佈 1.0 版本。現有資料未說明此版本的功能、變更或相容性。

hackernews · theanonymousone · 12月25日 18:01 · [社群討論](https://news.ycombinator.com/item?id=51052051)

**「背景」** 社群留言指出，現在的 Freenet 前身名為 Locutus；原本名為 Freenet 的專案則已更名為 Hyphanet。

**「社群討論」** 一名開發者讚賞 Freenet 採用 WebAssembly，但認為各平臺使用不同的應用程式二進位介面，會讓工具鏈難以自動支援平臺 API。另有留言認為強匿名性對 Freenet 的價值至關重要；現有資料不足以判定其匿名性強弱。

**標籤**: `#Freenet`, `#decentralized systems`, `#WebAssembly`, `#anonymity`

---

<a id="item-tech-news-9"></a>
### [網友質疑 Claude 退出訓練資料能否用於建立 RL 環境](https://news.ycombinator.com/item?id=51050528) ⭐️ 6.0/10

一篇 Hacker News 貼文質疑，使用者退出模型訓練後，Anthropic 是否仍可利用 Claude 的輸入與輸出紀錄建立強化學習（RL）環境。發文者指出，隱私政策一處允許為改善服務及研究使用資料，但不包括模型訓練；另一處則說明使用者可在帳戶設定中退出模型訓練。貼文未提供 Anthropic 實際使用退出訓練資料建立 RL 環境的證據，這個問題也沒有明確答案。

hackernews · dmitriisn · 12月25日 15:34

**「背景」** 強化學習會讓模型在不同環境中訓練；Anthropic 曾描述其模型會在多種環境下進行強化學習。這次問題在於，建立這類環境所使用的資料，是否也屬於退出模型訓練的範圍。

**「社群討論」** 有留言者認為退出後的資料不會用於解決類似問題，但未提供佐證；另有人質疑，除了訂閱價格與 API 費率的比較外，是否有證據顯示 Claude 訂閱方案屬於虧本補貼。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://alignment.anthropic.com/training/interventions/">Anthropic’s alignment training interventions | Anthropic Alignment Blog</a></li>

</ul>
</details>

**標籤**: `#Anthropic`, `#AI privacy`, `#Reinforcement learning`, `#Data governance`

---

<a id="item-tech-news-10"></a>
### [《The Grug Brained Developer》：以簡單開發對抗複雜性](https://grugbrain.dev/) ⭐️ 6.0/10

2022 年的程式設計文章《The Grug Brained Developer》主張以較簡單的方式開發軟體，並引發對複雜性、可維護性與抽象設計的討論。

hackernews · tosh · 12月25日 13:35 · [社群討論](https://news.ycombinator.com/item?id=51049398)

**「背景」** 文章以幽默的「Grug 腦袋開發者」口吻，將多年程式開發經驗整理成容易閱讀的建議。這篇文章並非新作，2022 年已有網站介紹過它。

**「社群討論」** 一位留言者建議開發者考慮數年後接手維護的人，盡量讓程式碼簡單明確。另一位則指出，混亂的程式碼也可能是許多區域性簡單的改動層層堆疊而成，問題在於抽象與架構不足，而非過多。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://grugbrain.dev/">The Grug Brained Developer</a></li>
<li><a href="https://adactio.com/links/19270">Adactio: Links— The Grug Brained Developer</a></li>

</ul>
</details>

**標籤**: `#software engineering`, `#code maintainability`, `#software complexity`, `#software architecture`

---
{% endraw %}
