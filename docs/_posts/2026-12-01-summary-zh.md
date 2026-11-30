---
layout: default
title: "Horizon Summary: 2026-12-01 (ZH)"
date: 2026-12-01
lang: zh
---

> 從 32 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Linux cgroup 記憶體壓力可能觸發 TCP 節流](#item-tech-news-1) ⭐️ 8.0/10
2. [ASML 與臺積電擬擴大 EUV 光罩尺寸](#item-tech-news-2) ⭐️ 8.0/10
3. [Nvdriver：以 Rust 編寫的開源 Nvidia Linux 驅動程式](#item-tech-news-3) ⭐️ 7.0/10
4. [亞馬遜擬直接出售自研 AI 晶片](#item-tech-news-4) ⭐️ 7.0/10
5. [微步線上永久下架開源滲透測試平臺 CyberStrikeAI](#item-tech-news-5) ⭐️ 7.0/10
6. [中國管制部分腿式機器人及相關技術出口](#item-tech-news-6) ⭐️ 7.0/10
7. [蘋果簽新聞合作協議，Siri AI 將引用報導](#item-tech-news-7) ⭐️ 7.0/10
8. [Roc 歷經八年推出 0.1.0 版](#item-tech-news-8) ⭐️ 6.0/10
9. [Anthropic 宣佈放緩前沿模型開發](#item-tech-news-9) ⭐️ 6.0/10
10. [作者稱藉助 Claude 找到矮行星候選天體](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Linux cgroup 記憶體壓力可能觸發 TCP 節流](https://www.cdn77.com/blog/debugging-nginx-linux-contribution) ⭐️ 8.0/10

CDN77 的文章探討 Linux cgroup 記憶體壓力與 TCP 節流的關聯，但目前未提供文章全文。根據留言者引用的文章內容，核心在掃描約 2 MB 的記憶體頁面後，若回收比例低於約 40%，就會將該 cgroup 的所有 socket 節流一秒；這項判斷不考慮整臺機器的可用記憶體。

hackernews · josefinaspidlen · 11月30日 13:15 · [社群討論](https://news.ycombinator.com/item?id=50699391)

**「背景」** Linux 的 cgroup 可將程式分組並管理資源，記憶體控制群組（memcg）則用於管理群組的記憶體。當群組內的記憶體回收不足時，核心會設定壓力旗標並縮小該群組所有 socket 的緩衝區；壓力解除後才恢復正常。

**「社群討論」** 留言者 rid 建議以開機引數 \`cgroup.memory=nosocket\` 作為可能的暫時解法，但代價是 socket 記憶體不再計入 cgroup 限額。另一名留言者質疑，為何記憶體壓力的判斷不納入整臺機器的可用記憶體。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.cdn77.com/blog/debugging-nginx-linux-contribution">Uncovering Hidden TCP Throttling in the Linux Kernel | CDN77.com</a></li>

</ul>
</details>

**標籤**: `#Linux kernel`, `#TCP`, `#cgroups`, `#network debugging`, `#memory management`

---

<a id="item-tech-news-2"></a>
### [ASML 與臺積電擬擴大 EUV 光罩尺寸](https://cn.nikkei.com/industry/itelectric-appliance/64910-2026-11-30-11-13-41.html) ⭐️ 8.0/10

據報導，ASML 與臺積電計畫將 EUV 微影裝置使用的光罩從 6 英吋見方擴大至 6 × 12 英吋，供 2 奈米之後的製程使用。兩家公司規劃在 2031 年前設立大型光罩試製線，並在 2033 年前讓新型曝光裝置實用化。報導稱，單純依尺寸推算，曝光製程的生產效率可能達到原來的兩倍；這並非實測結果。

telegram · zaihuapd · 11月30日 06:42

**「背景」** 光掩模是承載電路圖案的模板，EUV 微影裝置會將圖案投射到晶圓上。現行光掩模尺寸為 6 英寸見方，這項規格已有 30 多年未更新。

**標籤**: `#EUV lithography`, `#semiconductor manufacturing`, `#photomasks`, `#ASML and TSMC`

---

<a id="item-tech-news-3"></a>
### [Nvdriver：以 Rust 編寫的開源 Nvidia Linux 驅動程式](https://github.com/QuixiAI/nvdriver) ⭐️ 7.0/10

Nvdriver 被介紹為一款以乾淨室方式開發、使用 Rust 編寫的開源 Linux 核心驅動程式，目標是支援 Nvidia GPU。現有資料未說明其支援的 GPU、功能範圍或成熟度。

hackernews · rreyes1979 · 11月30日 12:24 · [社群討論](https://news.ycombinator.com/item?id=50698903)

**「背景」** NVIDIA 自 R515 驅動程式起，已以 GPL/MIT 雙重授權公開部分 Linux GPU 核心模組原始碼。Nvdriver 所稱的潔淨室開發，則是指不直接使用原始程式碼而獨立實作；其開發過程尚未獲得獨立確認。

**「社群討論」** 一名曾參與 GPU 驅動開發的留言者質疑，缺少硬體內部未公開的控制細節時，要如何可靠地開發驅動程式。另一名留言者則詢問 Nvdriver 與 Nvidia 既有的開放原始碼核心模組有何不同；現有資料未提供答案。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://developer.nvidia.com/blog/nvidia-releases-open-source-gpu-kernel-modules/">NVIDIA Releases Open -Source GPU Kernel Modules</a></li>

</ul>
</details>

**標籤**: `#Linux kernel`, `#GPU drivers`, `#Rust`, `#Nvidia`, `#open source`

---

<a id="item-tech-news-4"></a>
### [亞馬遜擬直接出售自研 AI 晶片](https://www.ithome.com/1/034/264.htm) ⭐️ 7.0/10

據彭博社報導，亞馬遜執行長安迪・賈西表示，公司計畫向其他企業出售自研 AI 晶片；亞馬遜此前主要出租晶片使用權。賈西估計，直接銷售可能讓晶片部門形成年規模達 500 億美元的業務；高層稱該業務年增逾 100%，並預估到 2027 年底規模可能達 1,000 億美元。創辦人貝佐斯認為，這項業務可能成為繼 Prime 會員、線上商城和 AWS 之後的第四大支柱；這些規模與地位均屬公司預測，而非已實現的成果。

telegram · zaihuapd · 11月30日 05:55

**「背景」** 亞馬遜的自研 AI 晶片包括 Trainium；此前公司主要出租晶片使用權，而非直接出售晶片。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://explainx.ai/blog/amazon-trainium-outside-aws-late-2027-jassy-bloomberg-what-is-confirmed-november-2026">Amazon Will Sell Trainium Chips Outside AWS in Late 2027 ...</a></li>

</ul>
</details>

**標籤**: `#Amazon`, `#AI chips`, `#Semiconductors`, `#Technology industry`

---

<a id="item-tech-news-5"></a>
### [微步線上永久下架開源滲透測試平臺 CyberStrikeAI](https://thehackernews.com/2026/11/threatbook-kills-open-source-version-of.html) ⭐️ 7.0/10

微步線上（ThreatBook）宣佈立即終止開源 AI 滲透測試平臺 CyberStrikeAI，並將該平臺及相關專案從 GitHub 等開源社群永久移除。微步線上今年 9 月底才收購該平臺，稱威脅行為者利用它自動化攻擊，並提醒使用者不要輕信仍可取得的分支版本之安全性與可靠性。Infrawatch 報告指出，CyberStrikeAI 佔其追蹤的 AI 攻擊框架偵測量的 19.7%，僅次於 ARTEX 的 51.4%。

telegram · zaihuapd · 11月30日 13:44

**「背景」** 滲透測試透過模擬攻擊尋找系統漏洞，但相關工具也可能被用於未經授權的攻擊。微步線上於今年 9 月底收購 CyberStrikeAI，該專案下架前已有超過 1,300 個 GitHub 分支。

**標籤**: `#AI安全`, `#滲透測試`, `#開源軟體`, `#網路威脅`

---

<a id="item-tech-news-6"></a>
### [中國管制部分腿式機器人及相關技術出口](https://www.news.cn/fortune/20261130/b5e6ada4ad54476bb917581e872cefb8/c.html) ⭐️ 7.0/10

中國商務部宣佈，將以維護國家安全為由，對部分先進腿式機器人及相關零元件和軟體實施出口管制。管制物件包括可用於偵察、排爆等軍事用途，以及具有軍民兩用特性的產品；出口商須先申請許可證。報導未說明具體技術門檻或生效日期。

telegram · zaihuapd · 11月30日 15:45

**「背景」** 軍民兩用技術是指既可用於民間活動，也可能被應用於軍事用途的技術。

**標籤**: `#robotics`, `#export-controls`, `#dual-use-technology`, `#china`

---

<a id="item-tech-news-7"></a>
### [蘋果簽新聞合作協議，Siri AI 將引用報導](https://www.macrumors.com/2026/11/30/news-deals-to-improve-siri-ai/) ⭐️ 7.0/10

蘋果宣佈與美聯社、BBC、CNN、《衛報》等新聞機構達成商業協議，讓 Siri AI 回答時事問題時可參考過往報導與突發新聞，並附上原文連結。合作方還包括澳洲廣播公司、南韓《朝鮮日報》和加拿大《環球郵報》。蘋果表示，隨著 Siri AI 向更多使用者開放，計畫增加合作媒體，包括地方新聞機構；報導未說明協議條款、技術實作或上線範圍。

telegram · zaihuapd · 11月30日 16:15

**「背景」** 時事資訊可能隨突發事件更新，因此回答這類問題需要參考近期報導。附上原文連結則能讓使用者前往原始報導，查閱更多資訊與脈絡。

**標籤**: `#蘋果`, `#Siri`, `#人工智慧`, `#新聞授權`

---

<a id="item-tech-news-8"></a>
### [Roc 歷經八年推出 0.1.0 版](https://rtfeldman.com/roc-0.1.0) ⭐️ 6.0/10

程式語言 Roc 在開發八年後推出 0.1.0 版。現有資料未提供此版本的功能變更或相容性細節。

hackernews · DrDeadCrash · 11月30日 12:15 · [社群討論](https://news.ycombinator.com/item?id=50698834)

**「背景」** Roc 是一門函式式程式語言；函式式程式設計以函式和資料轉換為核心。Roc 的設計目標包括快速編譯、執行效能與安全性保障，但這些目標不等同於實測結果。

**「社群討論」** 使用 Roc 兩年的開發者 niclas-ahden 稱讚其編譯速度、熱過載與錯誤處理，並分享了自己開發的 Joy 網頁框架。另一位開發者則表示，雖然 Roc 仍處於早期階段，但用它開發編劇軟體的體驗良好；也有留言者關心這類新語言能否支援網頁伺服器或圖形介面等較複雜的應用。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://freewares.org/news/roc-0-1-0-is-out-the-fast-friendly-functional-language-gets-its-first-numbered-release-after-eight-years">Roc 0.1.0 released: functional language&#x27;s first numbered ...</a></li>

</ul>
</details>

**標籤**: `#Roc`, `#programming languages`, `#software development`, `#developer tools`

---

<a id="item-tech-news-9"></a>
### [Anthropic 宣佈放緩前沿模型開發](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) ⭐️ 6.0/10

Anthropic 執行長 Dario Amodei 表示，公司每訓練出一個推進前沿能力的模型，前 14 天不會將它用於研發後續模型，以限制 AI 遞迴自我改進的速度。他說，下一代模型的預訓練已從 11 月推遲至 1 月，至少延後六週，以加強安全防護；若屆時進展仍不理想，還會繼續推遲。Amodei 稱延期並非因安全事件，而是公司主動提高安全標準；Anthropic 也推遲了一款前沿模型的全面內部部署，並在近期暫停公開發布新前沿模型。

hackernews · denysvitali · 11月30日 13:35 · [社群討論](https://news.ycombinator.com/item?id=50699609)

**「背景」** Horizon 9 月 13 日的日報曾報導，Amodei 已提出應放緩前沿 AI 發展，並引發對監管與市場壟斷的討論。遞迴自我改進是指利用 AI 增強後的能力，進一步開發更強的 AI。

**「社群討論」** 有評論者質疑，在競爭激烈的情況下，領先實驗室以外的業者為何會同意放慢腳步，也懷疑企業能否自願維持放緩。另有評論者主張國際合作，質疑競爭造成的資源消耗是否比共同研發更有益。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://darioamodei.com/post/we-must-pace-the-frontier">2026-09-13 — We must pace the frontier</a></li>

</ul>
</details>

**標籤**: `#frontier-ai`, `#ai-governance`, `#ai-industry`, `#competition`

---

<a id="item-tech-news-10"></a>
### [作者稱藉助 Claude 找到矮行星候選天體](https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate) ⭐️ 6.0/10

一名作者表示，自己在 Claude 協助下找到一個矮行星候選天體。現有資料未提供候選天體的軌道等技術細節，也不足以確認它已被認定為矮行星。

hackernews · nhatcher · 11月29日 23:39 · [社群討論](https://news.ycombinator.com/item?id=50693649)

**「背景」** 位於智利的薇拉・魯賓天文臺會重複觀測天空並公開資料，供研究者搜尋太陽系天體。辨認遠距離天體需要比對不同時間的觀測，並利用軌道模型判斷移動的光點是否來自同一物體。

**「社群討論」** 有評論者指出，Claude 的具體貢獻是找出軌道程式中的錯誤，並質疑它是否應在發現中獲得首要功勞。另一位評論者認為，Vera Rubin 天文臺反覆掃描天空所產生的公開資料，對此類發現更為關鍵。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate">Claude and I Found a Dwarf Planet Candidate</a></li>
<li><a href="https://www.scientificamerican.com/article/amateur-astronomers-and-ai-spot-a-potential-dwarf-planet/">Amateur astronomers and AI spot a potential dwarf planet</a></li>

</ul>
</details>

**標籤**: `#AI-assisted coding`, `#astronomy`, `#orbital mechanics`, `#scientific computing`

---