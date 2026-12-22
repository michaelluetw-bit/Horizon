---
layout: default
title: "Horizon Summary: 2026-12-23 (ZH)"
date: 2026-12-23
lang: zh
---

{% raw %}
> 從 34 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Git 2.98 改善大型儲存庫效能，為 3.0 鋪路](#item-tech-news-1) ⭐️ 8.0/10
2. [Samba 修復可洩露密碼雜湊的高危漏洞](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenWrt 25.12.7 修復 uhttpd 未登入命令執行漏洞](#item-tech-news-3) ⭐️ 8.0/10
4. [SGLang 1.0.1 擴增模型支援並調整映像檔](#item-tech-news-4) ⭐️ 7.0/10
5. [Claude Opus 5.6 預設資料保留引發疑問](#item-tech-news-5) ⭐️ 7.0/10
6. [Aurora Silicon 推出 Apple Silicon Linux 測試版](#item-tech-news-6) ⭐️ 7.0/10
7. [使用者稱 Claude 要求 Defense Access 才能完成 XSS 稽核](#item-tech-news-7) ⭐️ 7.0/10
8. [Claude Opus 5.6 登上 Artificial Analysis 榜首](#item-tech-news-8) ⭐️ 7.0/10
9. [OpenAI 推出 GPT-6.2 Cyber，公佈 Chrome 漏洞利用測試成績](#item-tech-news-9) ⭐️ 7.0/10
10. [Kimi K3.2 Flash 推出，API 與模型權重將開放](#item-tech-news-10) ⭐️ 7.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Git 2.98 改善大型儲存庫效能，為 3.0 鋪路](https://blog.github.com/open-source/git/highlights-from-git-2-98/) ⭐️ 8.0/10

據報導，Git 2.98 提升了推送至大型儲存庫，以及使用 alternates 共用物件的儲存庫效能。新版包含 707 個非合併提交，並為 git history 新增 squash 子命令。版本號從 2.56.1 跳至 2.98，意在提示 3.0 將近；目前計畫在 2.99 之後推出 3.0，但時間未定。Git 3.0 計畫讓新儲存庫預設使用 SHA-256 和 reftable，並要求從原始碼建置時使用 Rust；這些並非 2.98 已實施的變更。

telegram · zaihuapd · 12月22日 05:53

**「背景」** Git 的 alternates 機制可讓儲存庫共用物件。reftable 則是 Git 用來儲存分支、標籤等參照的格式。

**標籤**: `#Git`, `#version control`, `#repository performance`, `#Rust`, `#SHA-256`

---

<a id="item-tech-news-2"></a>
### [Samba 修復可洩露密碼雜湊的高危漏洞](https://www.samba.org/samba/security/CVE-2026-125632.html) ⭐️ 8.0/10

Samba 發布 4.25.4、4.24.11 和 4.23.15，修復影響 3.4.0 以來版本的 CVE-2026-125632，該漏洞的 CVSS 分數為 9.8。匿名攻擊者每次請求最多可讀取 8 KiB 伺服器記憶體，可能竊取密碼雜湊，甚至接管網域控制站。

telegram · zaihuapd · 12月22日 06:31

**「背景」** svcctl 是 Samba 的服務控制介面。在 4.16.0 之前的版本中，該服務預設執行於處理攻擊者連線的 smbd 程式內，因此洩露範圍限於該程式的記憶體。

**「管理員應注意」** 管理員應更新 Samba；若懷疑已遭攻擊，也應更換相關密碼，因為更新不會使已洩露的密碼失效。設定「restrict anonymous = 2」可阻止匿名攻擊，但有帳號的使用者仍可能利用此漏洞。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.samba.org/samba/security/CVE-2026-125632.html">Samba - Security Announcement Archive</a></li>
<li><a href="https://www.samba.org/samba/security/CVE-2026-125632.html">Samba - Security Announcement Archive</a></li>

</ul>
</details>

**標籤**: `#Samba`, `#安全漏洞`, `#記憶體洩露`, `#系統管理`

---

<a id="item-tech-news-3"></a>
### [OpenWrt 25.12.7 修復 uhttpd 未登入命令執行漏洞](https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html) ⭐️ 8.0/10

OpenWrt 發布 25.12.7，修復 uhttpd 中一項 CVSS 9.8 漏洞；據專案表示，所有含有 uhttpd-mod-ubus 的版本都受影響，相關程式碼可追溯至 2013 年。能連線至路由器網頁介面的攻擊者可能無需登入，即以 root 身分執行命令，但目前僅在一個建置版本上展示過 root 命令執行。預設防火牆不允許從網際網路存取該服務；已停止支援的 24.10 系列沒有專門修補程式。

telegram · zaihuapd · 12月22日 11:40

**「背景」** Horizon 12 月 10 日的日報曾報導，OpenWrt 改為在下一個主要版本推出時結束前一版的安全支援，當時只有 25.12 系列獲得修補。OpenWrt 發行說明指出，許多情況下可使用 sysupgrade 從 24.10 升級至 25.12，並嘗試保留設定。

**「影響」** 使用者應更新至已修補版本，並限制可連線至路由器網頁介面的裝置；即使介面未對外網開放，可存取該介面的網路使用者仍可能構成風險。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.theregister.com/security/2026/12/09/openwrt-shrinks-security-support-window-citing-its-small-and-part-time-team/5315472">2026-12-10 — OpenWrt Shortens Security Support for Major Releases</a></li>
<li><a href="https://openwrt.org/releases/25.12/notes-25.12.7">[ OpenWrt Wiki] OpenWrt 25 . 12 . 7 - Service Release - 21. December...</a></li>

</ul>
</details>

**標籤**: `#OpenWrt`, `#router security`, `#remote code execution`, `#uhttpd`

---

<a id="item-tech-news-4"></a>
### [SGLang 1.0.1 擴增模型支援並調整映像檔](https://github.com/sgl-project/sglang/releases/tag/v1.0.1) ⭐️ 7.0/10

SGLang 1.0.1 已發布，新增 Qwen4-35B-A3B、Mistral-Large-4 等語言與視覺語言模型，並支援多款擴散及視覺語言動作模型。新版可透過 \`--training-free-loop\` 在推論時重複執行模型中間層，無須重新訓練；也支援將稠密模型的 BF16 或 FP8 檢查點直接以 NVFP4 格式提供服務。發布說明列出 485 位貢獻者提交的 2,256 個 PR，並提供多項特定模型與硬體組合的效能資料。

github · Fridge003 · 12月22日 05:08

**「背景」** Horizon 12 月 6 日的日報曾報導，SGLang 1.0 啟動 1.x 版本系列，強化對無效請求和不支援設定的驗證，並新增 12 個模型及 Cambricon MLU 支援。1.0.1 接續擴增模型支援，並調整執行環境與映像檔配置。

**「升級注意」** 升級時，使用者需注意 1.0.1 要求 PyTorch 2.15 for CUDA 13.4，安裝時須指定 PyTorch 的 cu134 額外套件索引。Docker Hub 也改為各平臺獨立儲存庫：NVIDIA 正式版仍使用 \`lmsysorg/sglang\`，AMD 則改用 \`lmsysorg/sglang-rocm\`；nightly 映像檔另有獨立儲存庫。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/sgl-project/sglang/releases/tag/v1.0.0">2026-12-06 — SGLang 1.0 Tightens Validation and Replaces Its Router</a></li>

</ul>
</details>

**標籤**: `#SGLang`, `#AI infrastructure`, `#model support`, `#open source`

---

<a id="item-tech-news-5"></a>
### [Claude Opus 5.6 預設資料保留引發疑問](https://claude.com/changelog/claude-opus-5-6-data-retention) ⭐️ 7.0/10

Anthropic 公告的標題指出，Claude Opus 5.6「預設要求保留資料」。目前提供的公告內容不足以確認保留期限、適用範圍，以及使用者是否能關閉保留。

hackernews · borisjabes · 12月22日 17:21 · [社群討論](https://news.ycombinator.com/item?id=51009951)

**「背景」** 零資料保留（ZDR）是一種不保留使用者資料的安排。Anthropic 提醒已有 ZDR 的使用者，切換至 Opus 5.6 前應確認是否有資格繼續使用該安排。

**「社群討論」** 有留言者指出，「要求保留」與「預設保留」對能否關閉保留有不同暗示，認為公告標題措辭不清。另一名自稱律師的留言者表示，基於維護客戶機密的考量，他一直無法將 Claude 用於法律工作。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://claude.com/changelog/claude-opus-5-6-data-retention">Claude Opus 5 . 6 requires data retention by... | Claude by Anthropic</a></li>

</ul>
</details>

**標籤**: `#Anthropic`, `#Claude`, `#data retention`, `#AI privacy`

---

<a id="item-tech-news-6"></a>
### [Aurora Silicon 推出 Apple Silicon Linux 測試版](https://aurorasilicon.org/) ⭐️ 7.0/10

Aurora Silicon 發布 Linux 測試版公告，目標是在 Apple Silicon Mac 上執行 Linux。專案標題宣稱涵蓋 M1 至 M6，但現有資料不足以確認所有晶片與機型的支援狀況。

hackernews · jgoyvaerts · 12月22日 13:38 · [社群討論](https://news.ycombinator.com/item?id=51006486)

**「背景」** Horizon 的 9 月 7 日摘要曾報導，Asahi Linux 宣佈正式支援 Apple M3 晶片。Aurora Silicon 的下載檔案則列出一款可將 Linux 安裝在 macOS 旁的 Mac 安裝程式，提供 Omarchy、Fedora、Debian 等發行版選項。

**「社群討論」** 一名留言者表示，已在 M1 Air、M4 Air 和 M5 Max MacBook Pro 上使用數月的 alpha 版，認為日常使用表現良好，但 M3 機型的遊戲效能仍待改善。另一名留言者則因不喜歡 Omarchy 而表示會等待其他支援 M5 的分支。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://aurorasilicon.org/docs/download/">Download | Aurora Silicon</a></li>
<li><a href="https://asahilinux.org/2026/09/m2-episode-1/">2026-09-07 — Asahi Linux on M3</a></li>

</ul>
</details>

**標籤**: `#Linux`, `#Apple Silicon`, `#ARM`, `#Operating Systems`

---

<a id="item-tech-news-7"></a>
### [使用者稱 Claude 要求 Defense Access 才能完成 XSS 稽核](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) ⭐️ 7.0/10

一名使用者表示，Claude 不願完成對其本人網站的跨站指令碼攻擊（XSS）稽核，除非取得「Defense Access」。現有資料只有標題與部分討論，無法確認限制的具體條件或是否為 Anthropic 的全面政策。

hackernews · hoodied · 12月22日 06:05 · [社群討論](https://news.ycombinator.com/item?id=51002442)

**「背景」** XSS 是一種攻擊方式，利用網站漏洞讓惡意指令碼在使用者瀏覽器中執行。Anthropic 的網路安全驗證計畫說明指出，申請 Defense Access 的組織須能證明已啟用多因素驗證，並至少每七天更換 API 金鑰。

**「社群討論」** 一名留言者認為，防禦與攻擊技術具有兩用性，但限制安全稽核也可能讓 AI 產生的程式碼缺陷更難清除。另一名留言者則表示，自己從事硬體驅動程式與驗證工作時，也遇到 Claude 將任務視為需要安全存取許可權的情況。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://support.claude.com/en/articles/14604842-cyber-verification-program">Cyber Verification Program | Claude Help Center</a></li>

</ul>
</details>

**標籤**: `#AI Safety`, `#Security Auditing`, `#Claude`, `#Developer Tools`

---

<a id="item-tech-news-8"></a>
### [Claude Opus 5.6 登上 Artificial Analysis 榜首](https://simonwillison.net/2026/Dec/21/artificial-analysis/) ⭐️ 7.0/10

Anthropic 發布 Claude Opus 5.6 與 Sonnet 5.6，Simon Willison 報導兩者定價與前代相同。Artificial Analysis 稱，Opus 5.6 在其 Intelligence Index 的最高運算強度設定下得分 65，比先前第一名 Fable 5.2 高 3 分，每項任務成本則不到後者的一半。該機構也稱，Opus 5.6 在低強度下得分 59，高於 Opus 5.5 最高強度的 55 分；引文未說明測試方法。

rss · Simon Willison · 12月21日 23:59

**「背景」** Artificial Analysis 的每項任務成本是 Intelligence Index 任務成本的加權平均值，不能直接等同於模型的標價。

**「使用影響」** Anthropic 另稱，將從下一款 Opus 起禁止使用模型進行大型語言模型預訓練研究，但其內部研究模型不受此限制。來源未釐清這項限制是否適用於 Opus 5.6。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://artificialanalysis.ai/">AI Model &amp; API Providers Analysis | Artificial Analysis</a></li>

</ul>
</details>

**標籤**: `#anthropic`, `#large-language-models`, `#ai-benchmarks`, `#llm-pricing`

---

<a id="item-tech-news-9"></a>
### [OpenAI 推出 GPT-6.2 Cyber，公佈 Chrome 漏洞利用測試成績](https://x.com/OpenAI/status/2135114759423078503) ⭐️ 7.0/10

OpenAI 推出網路安全模型 GPT-6.2 Cyber，稱它是該公司在發現漏洞利用方式、撰寫修補程式及對修復進行紅隊測試方面表現最佳的模型。OpenAI 的圖表顯示，該模型在 ExploitBench Plus 的 Chrome ACE 測試中達到 82.7%；來源未提供測試方法或獨立驗證。OpenAI 也擴大 GPT-6 Astra 與 GPT-6.1 Sol 的 Daybreak Blue alpha 測試，並計畫在新年向防禦方開放更多模型。

telegram · zaihuapd · 12月22日 00:46

**「背景」** ACE 指任意程式碼執行，通常是衡量攻擊者能否利用漏洞執行自選程式碼。OpenAI 表示，GPT-6.2 Cyber 可透過 Daybreak Red 搶先使用。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://openai.com/index/introducing-gpt-6-2-cyber/">Introducing GPT ‑ 6 . 2 Cyber and cyber-critical models in... | OpenAI</a></li>

</ul>
</details>

**標籤**: `#人工智慧`, `#網路安全`, `#漏洞利用`, `#基準測試`

---

<a id="item-tech-news-10"></a>
### [Kimi K3.2 Flash 推出，API 與模型權重將開放](https://mp.weixin.qq.com/s/y3ARlOFyQjcdhjWur7eg4g) ⭐️ 7.0/10

月之暗面發布首款 Flash 模型 Kimi K3.2 Flash，稱其支援 100 萬 token 上下文及圖片、影片輸入，12 月 22 日起陸續上線 Kimi 產品，預計 24 小時內覆蓋所有使用者。API 和模型權重預計未來數週開放；API 每 100 萬 token 輸入價格為人民幣 2 元、輸出為 8 元，快取命中為 0.04 元。公司表示，此模型適合高頻任務，但處理難題仍不及 K3.1 Pro。

telegram · zaihuapd · 12月22日 02:09

**「背景」** 上下文視窗是模型處理任務時可納入的資訊範圍，token 則是計量模型處理內容的單位。

**標籤**: `#large language models`, `#multimodal AI`, `#model pricing`, `#Moonshot AI`

---
{% endraw %}
