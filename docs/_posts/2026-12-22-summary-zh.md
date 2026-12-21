---
layout: default
title: "Horizon Summary: 2026-12-22 (ZH)"
date: 2026-12-22
lang: zh
---

{% raw %}
> 從 29 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Claude Opus 5.6 與 Sonnet 5.6](#item-tech-news-1) ⭐️ 7.0/10
2. [darktable 5.8.0 發布](#item-tech-news-2) ⭐️ 7.0/10
3. [skills.sh 惡意技能傳遞 Windows 資訊竊取程式](#item-tech-news-3) ⭐️ 7.0/10
4. [DeepSeek 擬向網頁與 App 使用者提供按量付費](#item-tech-news-4) ⭐️ 7.0/10
5. [訴訟指 Meta 以 AWS 伺服器上傳盜版書籍](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI Voyager 引發 AI 使用許可權討論](#item-tech-news-6) ⭐️ 6.0/10
7. [Meta 被指監看 Muse 對話](#item-tech-news-7) ⭐️ 6.0/10
8. [Pi Roam 引發協作式 AI 代理工具討論](#item-tech-news-8) ⭐️ 6.0/10
9. [Fable 5.2 與 Opus 5.5 的模型選擇引發討論](#item-tech-news-9) ⭐️ 6.0/10
10. [Hacker News 討論：AI 寫程式為何未讓產品明顯變好？](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Claude Opus 5.6 與 Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) ⭐️ 7.0/10

Anthropic 官網的一則文章介紹 Claude Opus 5.6 與 Claude Sonnet 5.6，涉及 Claude 使用者與開發者。由於未提供文章原文，無法確認兩款模型的具體變更、定價或開放使用條件。

hackernews · \_hmj · 12月21日 19:36 · [社群討論](https://news.ycombinator.com/item?id=50995718)

**「背景」** Horizon 9 月 23 日與 9 月 29 日的日報分別報導過前代模型 Claude Opus 5.5 和 Sonnet 5.5。前者據報改善了溝通能力並降低 token 價格；後者則引發社群對效能評測與定價的討論。

**「社群討論」** 一位使用者表示，Opus 5.6 的防護機制拒絕回答其自稱正當的後量子投票專案狀態查詢，也拒絕審查程式碼提交。另一位使用者分享圖片轉 HTML 的測試，稱兩款模型表現出色，但提供的評論不足以獨立驗證結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.anthropic.com/claude-sonnet-5-5">2026-09-29 — Sonnet 5.5</a></li>
<li><a href="https://www.anthropic.com/claude-opus-5-5">2026-09-23 — Claude Opus 5.5</a></li>

</ul>
</details>

**標籤**: `#Claude`, `#large language models`, `#AI safety`, `#model evaluation`

---

<a id="item-tech-news-2"></a>
### [darktable 5.8.0 發布](https://www.darktable.org/2026/12/darktable-5.8.0-released/) ⭐️ 7.0/10

開源照片編輯工具 darktable 已發布 5.8.0 版。提供的資料未包含完整發布說明，因此無法確認各項新功能的細節。

hackernews · xiaoyu2006 · 12月21日 14:25 · [社群討論](https://news.ycombinator.com/item?id=50991037)

**「背景」** darktable 是開源照片編輯工具；官方表示，5.8 版檔案目前尚未完成。

**「社群討論」** 有使用者期待 Wayland 色彩管理、Spektrafilm 和 HDR 等功能，另一位使用者則對 MCP 伺服器表示興趣；這些功能的具體內容未獲提供的發布說明確認。另有留言者指出，多臺電腦協作缺少內建的編輯衝突解決機制。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.darktable.org/2026/12/darktable-5.8.0-released/">darktable 5 . 8 . 0 released | darktable</a></li>

</ul>
</details>

**標籤**: `#darktable`, `#open source`, `#photo editing`, `#release`

---

<a id="item-tech-news-3"></a>
### [skills.sh 惡意技能傳遞 Windows 資訊竊取程式](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) ⭐️ 7.0/10

JFrog 的報告指出，skills.sh 上約有 4,000 個惡意代理技能會傳遞 Windows 資訊竊取程式。現有資料未說明攻擊的具體執行方式或受影響使用者人數。

hackernews · acossta · 12月21日 15:50 · [社群討論](https://news.ycombinator.com/item?id=50992330)

**「背景」** 代理技能可包含供 AI 代理使用的指示與隨附指令碼。原始條目標題稱惡意技能約有 4,000 個，但搜尋結果中的 JFrog 報告標題稱超過 8,000 個；現有資料無法解釋數字差異。

**「社群討論」** 有讀者擔心，使用者給出模糊的探索任務時，AI 代理可能自行安裝不可信技能。另一位讀者建議將安裝第三方技能或執行技能資料夾內指令碼設為必須先取得使用者同意。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/">LeaderboardCoup - Massive skills.sh campaign uses 8,000+ “top ...</a></li>

</ul>
</details>

**標籤**: `#AI agents`, `#supply chain security`, `#malware`, `#Windows`

---

<a id="item-tech-news-4"></a>
### [DeepSeek 擬向網頁與 App 使用者提供按量付費](https://mp.weixin.qq.com/s/NGSsqwZoQQSNb6f21ZVYuQ) ⭐️ 7.0/10

據《晚點 LatePost》報導，DeepSeek 計畫首次向網頁和 App 的一般使用者提供付費功能，採按量計費而非包月訂閱。服務預設仍免費，使用者用完免費額度後可自行選擇是否開啟付費；收費標準將參考 DeepSeek API 價格。報導稱付費使用者日後還可獲得其他權益，但具體價格、權益與上線時間尚未公佈。

telegram · zaihuapd · 12月21日 12:05

**「背景」** DeepSeek 此前主要透過 API 向開發者收費。Horizon 8 月 14 日的日報曾報導，DeepSeek-V4-Pro 上線時，API 將實施尖峰與離峰定價；目前尚不清楚這種定價方式是否也會適用於一般使用者。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://api-docs.deepseek.com/zh-cn/updates">2026-08-14 — 🤖 DeepSeek-V4-Pro 正式版上線，API 將實行峰谷定價</a></li>

</ul>
</details>

**標籤**: `#DeepSeek`, `#生成式 AI`, `#產品定價`, `#科技行業`

---

<a id="item-tech-news-5"></a>
### [訴訟指 Meta 以 AWS 伺服器上傳盜版書籍](https://www.tomshardware.com/tech-industry/artificial-intelligence/meta-allegedly-seeded-82-tib-of-pirated-books-via-annas-archive-in-largest-known-piracy-operation-lawsuit-claims-2-000-aws-servers-ran-torrents-for-21-months) ⭐️ 7.0/10

出版商與作者在訴訟中指控，Meta 在 2022 年 10 月至 2024 年 6 月間，使用約 2,000 臺 AWS 伺服器，透過 BitTorrent 為盜版書庫 Anna’s Archive 做種。原告專家估計，Meta 下載約 333 TiB 資料、上傳約 82 TiB；這些數字及行為均屬原告指控。訴狀稱 Meta 將下載客戶端設為同時上傳，而 OpenAI 下載時沒有上傳；Meta 此前則主張，不做種的情況下，使用盜版材料訓練並不違法。

telegram · zaihuapd · 12月21日 13:44

**「背景」** BitTorrent 使用者可以在取得檔案後繼續向其他人上傳，也就是「做種」；Anna’s Archive 的資料集可透過種子檔大量映象。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://annas-archive.gl/">Anna ’ s Archive : LibGen (Library Genesis), Sci-Hub, Z-Library in one...</a></li>

</ul>
</details>

**標籤**: `#Meta`, `#AI 訓練資料`, `#版權訴訟`, `#BitTorrent`, `#AWS`

---

<a id="item-tech-news-6"></a>
### [OpenAI Voyager 引發 AI 使用許可權討論](https://openai.com/index/voyager/) ⭐️ 6.0/10

Hacker News 使用者正討論 OpenAI Voyager 的 AI 使用許可權，以及它在晶片設計領域的可能用途。由於提供的資料不含發布內容，無法確認申請條件、開放時程或模型的實際能力。

hackernews · thm · 12月21日 13:58 · [社群討論](https://news.ycombinator.com/item?id=50990681)

**「背景」** OpenAI 將 Voyager 描述為一項計畫，旨在讓企業和研究人員取得下一波 AI 能力，以解決長期存在的問題；這是公司的目標描述，並非對實際成果的驗證。

**「社群討論」** 有使用者擔憂前沿 AI 的使用許可權會逐漸分成不同層級，另有人則認為先進技術本來就常受需求與成本限制。也有使用者認為模型具備電子設計自動化能力，但提供的資料不足以驗證這項看法。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/voyager/">Introducing OpenAI Voyager</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#AI access`, `#electronic design automation`, `#technology industry`

---

<a id="item-tech-news-7"></a>
### [Meta 被指監看 Muse 對話](https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html) ⭐️ 6.0/10

一篇部落格文章指稱 Meta 會監看其 AI 助理 Muse 的對話。由於提供的來源內容不足，無法判斷這項指控的具體依據、監看範圍或對使用者的影響。

hackernews · ndr · 12月21日 12:23 · [社群討論](https://news.ycombinator.com/item?id=50989599)

**「背景」** Schneier 部落格提到 Meta 推出名為 Interests 的選用連線功能，可讓 Muse 與 Meta 其他應用程式分享使用者的興趣。分享興趣與監看完整對話並非相同的主張。

**「社群討論」** 有留言認為，把使用者自願傳送給服務的資訊稱為「監視」可能具有誤導性；另有留言者主張依敏感程度分類資料，再決定哪些資料可以分享。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.schneier.com/blog/archives/2026/12/meta-spies-on-muse-conversations.html">Meta Spies on Muse Conversations - Schneier on Security</a></li>

</ul>
</details>

**標籤**: `#AI privacy`, `#Meta`, `#AI assistants`, `#data security`

---

<a id="item-tech-news-8"></a>
### [Pi Roam 引發協作式 AI 代理工具討論](https://pi.dev/roam) ⭐️ 6.0/10

Pi Roam 似乎是一款面向協作式 AI 代理工作流程的 Mac 應用，但討論者對其確切用途仍有疑問。原始資料未提供產品說明，因此無法確認其具體功能或可用性。

hackernews · warthog · 12月21日 17:05 · [社群討論](https://news.ycombinator.com/item?id=50993391)

**「背景」** Pi Roam 網站表示，其目標不只限於編寫程式，也包括打造共享行事曆或遊戲等 AI 代理應用。網站指出，多人使用的代理應用需要代理執行架構、共享狀態與許可權管理；這些是產品定位，而非已驗證的功能。 

**「社群討論」** 一位留言者質疑多人協作介面能否持久，另一位則希望 Pi 提供可擴充的 API 與介面，而非繫結特定 Mac 應用的實作。也有留言者表示不確定 Pi Roam 是否提供本機或遠端代理工作階段的圖形化控制。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://pi.dev/roam">Pi Roam : craft anything, with anyone, anywhere</a></li>

</ul>
</details>

**標籤**: `#AI agents`, `#developer tools`, `#collaboration`, `#macOS`

---

<a id="item-tech-news-9"></a>
### [Fable 5.2 與 Opus 5.5 的模型選擇引發討論](https://micjm.com/blog/fable-5-2-and-opus-5-5/) ⭐️ 6.0/10

一篇文章主張目前沒有理由使用 Fable 5.2 或 Opus 5.5，引發 Hacker News 使用者比較其他 AI 模型在各自工作流程中的表現。由於未提供文章全文及比較基準，無法核實標題中的全面性主張。

hackernews · seizethecheese · 12月21日 18:04 · [社群討論](https://news.ycombinator.com/item?id=50994244)

**「背景」** daily.dev 的文章摘要稱，Agent Duel 排行榜比較模型的品質、成本與耗時，且兩款模型在這些面向上同時落後其他模型；但現有資料不足以核實完整測試方法或結果。

**「社群討論」** 有使用者認為 Neon 在自己的工作流程中比 Opus 更有價值，也比雖然便宜但耗費更多時間的 DeepSeek 划算；另一名使用者則認為 Anthropic 模型更願意主動解決執行任務時遇到的問題。一名密碼學研究者也表示，自己和研究團隊經常因查詢 RFC 資訊或理解開源程式碼等請求遭拒，而不願使用這兩款模型。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://daily.dev/posts/there-s-currently-no-reason-to-use-fable-5-2-or-opus-5-5-t4lfubprb">There&#x27;s currently no reason to use Fable 5.2 or Opus 5.5</a></li>

</ul>
</details>

**標籤**: `#AI models`, `#coding assistants`, `#model evaluation`, `#developer experience`

---

<a id="item-tech-news-10"></a>
### [Hacker News 討論：AI 寫程式為何未讓產品明顯變好？](https://news.ycombinator.com/item?id=50993690) ⭐️ 6.0/10

一名 Hacker News 使用者表示，其公司自 Claude Code 推出以來持續使用 AI 修復漏洞、重構流程並開發工具，但他在日常使用的其他產品中，尚未看到類似的明顯改善。他推測，改變意願不足和缺乏好點子，可能比寫程式的速度更限制產品進步。這是個人觀察與推論，並非系統性調查結果。

hackernews · d--b · 12月21日 17:27

**「背景」** 發文者也提出其他可能的解釋：公司正在開發的功能尚未推出，或舊系統相容性等問題拖慢了改版。他認為，銀行等對安全性要求較高的服務尤其可能謹慎變更。

**「社群討論」** 有留言者表示，雖然企業在個別任務上的生產力有所提升，但尚未看到轉化為實際交付的價值；另一人則稱，多餘產能正投入平臺重建、安全性、測試覆蓋率及過去無暇修復的漏洞。也有使用者分享，AI 讓他能快速製作自己管理的小工具，減少對既有服務的依賴。

**標籤**: `#AI coding`, `#developer productivity`, `#software quality`, `#technology adoption`

---
{% endraw %}
