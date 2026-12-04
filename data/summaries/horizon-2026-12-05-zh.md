# Horizon 每日快遞 - 2026-12-05

> 從 38 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [Chrome 計畫停止信任使用 ECDSA P-256 的 CA 金鑰](#item-tech-news-1) ⭐️ 8.0/10
2. [Qwen4-35B-A3B 開放多模態模型權重](#item-tech-news-2) ⭐️ 8.0/10
3. [使用者稱 Vertex AI 帳單達 7.6 萬美元，預算警示延遲 10 小時](#item-tech-news-3) ⭐️ 7.0/10
4. [報告指控美國銀行向 Reddit、X 分享社會安全號碼](#item-tech-news-4) ⭐️ 7.0/10
5. [AI 是否重現 NSA 已知的橢圓曲線攻擊？](#item-tech-news-5) ⭐️ 6.0/10
6. [CleanYourTV 協助移除 Android TV 和 Google TV 廣告](#item-tech-news-6) ⭐️ 6.0/10
7. [Claude 仍受舊式越獄手法影響](#item-tech-news-7) ⭐️ 6.0/10
8. [eMudhra d=4 私鑰搜尋：作者稱幾乎找到金鑰](#item-tech-news-8) ⭐️ 6.0/10
9. [以 Actor 模型構想無執行緒作業系統](#item-tech-news-9) ⭐️ 6.0/10
10. [開放權重模型與專有模型的差距](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [Chrome 計畫停止信任使用 ECDSA P-256 的 CA 金鑰](https://blog.google/security/keeping-https-connections-safe-in-chrome/) ⭐️ 8.0/10

Chrome 計畫自 2027 年 3 月 15 日起停止信任使用 ECDSA P-256 金鑰的憑證授權機構（CA）。受影響網站可能需要更換憑證鏈，否則 Chrome 將顯示全頁警告；這項變更目前仍屬計畫。

hackernews · arwt · 12月4日 05:16 · [社群討論](https://news.ycombinator.com/item?id=50756729)

**「背景」** 瀏覽器透過驗證 HTTPS 憑證鏈及其簽章，確認網站憑證是否可追溯至受信任的憑證授權機構（CA）。ECDSA P-256 可用於數位簽章；CA 的簽章金鑰與建立連線時使用的金鑰交換機制用途不同。

**「社群討論」** 有讀者猜測 P-256 可能已被攻破，但提供的資訊不足以證實此事。另有讀者詢問舊版 Windows Server 上的 IIS 是否會受影響；這項疑問尚無定論，且 Chrome 公告涉及 CA 金鑰，不應直接等同於對 TLS 金鑰交換的限制。

**標籤**: `#Chrome`, `#HTTPS`, `#certificate authorities`, `#cryptography`

---

<a id="item-tech-news-2"></a>
### [Qwen4-35B-A3B 開放多模態模型權重](https://mp.weixin.qq.com/s/Mbuj_B5_cB-M-ZEtW_3_Ug) ⭐️ 8.0/10

千問團隊在魔搭社群與 Hugging Face 開放 Qwen4-35B-A3B 模型權重，開發者可依 Apache 2.0 授權免費下載、部署及商用。這款原生多模態模型採用混合專家架構，支援百萬詞元上下文，每次推論啟用 30 億個引數。團隊表示量化版本可在單張顯示卡上執行，但報導未提供具體硬體需求或效能測試資料。

telegram · zaihuapd · 12月4日 02:50

**「技術背景」** 混合專家（MoE）架構會依輸入為每個詞元選擇部分專家參與運算，因此啟用的引數量可小於模型總引數量。量化則以較低精度表示模型引數，通常能降低記憶體需求，但實際需求仍取決於量化方式及使用條件。

**標籤**: `#Qwen`, `#multimodal models`, `#mixture of experts`, `#open-weight models`

---

<a id="item-tech-news-3"></a>
### [使用者稱 Vertex AI 帳單達 7.6 萬美元，預算警示延遲 10 小時](https://www.reddit.com/r/googlecloud/comments/1yazk1p/google_sent_me_to_collections_20min_vertex_ai/) ⭐️ 7.0/10

一名 Google Cloud 使用者表示，Vertex AI 產生了 7.6 萬美元帳單，且帳款已轉交催收。該使用者稱原定 20 分鐘的預算警示晚了 10 小時才發出；現有資訊無法確認延遲原因。

hackernews · sheep1165 · 12月4日 13:35 · [社群討論](https://news.ycombinator.com/item?id=50760520)

**「背景」** 雲端預算警示會在費用達到設定門檻時通知使用者，與限制支出金額的硬性上限不同；警示延遲時，費用仍可能繼續累積。

**「對使用者的影響」** Google Cloud 使用者可評估設定已正式推出的專案支出上限，以降低支出失控風險，而非僅依賴預算警示。現有資訊不足以判定這項功能是否能避免這起事件。

**「社群討論」** 有評論者認為，預算警示不如硬性支出上限可靠。另一名評論者表示，Google Cloud 的預算上限功能自 2026 年 10 月 30 日起全面開放，並涵蓋 Vertex AI；這項說法未經獨立確認。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://cloud.google.com/blog/topics/cost-management/google-cloud-spend-caps-now-generally-available">Google Cloud spend caps now generally available</a></li>
<li><a href="https://cloud.google.com/blog/topics/cost-management/introducing-spend-caps-ai-cost-visibility-next26">Introducing Spend Caps AI Cost Visibility Next &#x27;26 | Google Cloud Blog</a></li>

</ul>
</details>

**標籤**: `#Google Cloud`, `#Vertex AI`, `#cloud cost management`, `#budget alerts`

---

<a id="item-tech-news-4"></a>
### [報告指控美國銀行向 Reddit、X 分享社會安全號碼](https://www.melurna.com/research/psa-online-forms-can-collect-your-data-even-if-you-never-hit-submit/) ⭐️ 7.0/10

一篇研究報告指控美國銀行將社會安全號碼資料分享給廣告平臺 Reddit 與 X。目前未提供報告內文，涉及哪些銀行、傳送方式及影響範圍均無法確認。

hackernews · DeepLogin · 12月4日 12:37 · [社群討論](https://news.ycombinator.com/item?id=50759957)

**「雜湊與隱私」** 雜湊會將資料轉換成固定長度的數值，但並非加密。美國社會安全號碼的可能組合有限，若雜湊時未加入隨機鹽值，攻擊者可預先計算並比對雜湊值，找出原始號碼；目前提供的資料未確認相關資料是否加鹽。

**「社群討論」** 有留言者表示，銀行傳送的是雜湊值，而且可能在使用者提交表單前就已傳送；這些說法尚未獲得確認。留言者也指出，由於社會安全號碼的可能組合有限，若雜湊未妥善加鹽，可能透過預先計算的對照表還原；目前無法確認實際做法。

**標籤**: `#data privacy`, `#banking security`, `#advertising tracking`, `#hashing`

---

<a id="item-tech-news-5"></a>
### [AI 是否重現 NSA 已知的橢圓曲線攻擊？](https://an.dywa.ng/ecc.html) ⭐️ 6.0/10

一篇討論提出疑問：AI 是否重新發現了一種美國國家安全域性（NSA）早已知道的橢圓曲線密碼學攻擊。所提供的資料未證實 AI 發現了這類攻擊，也未證實 NSA 曾掌握相關弱點；文章原文亦未提供，相關說法目前屬於推測。

hackernews · cbeuw · 12月4日 16:00 · [社群討論](https://news.ycombinator.com/item?id=50762585)

**「背景」** 橢圓曲線密碼學與模指數 Diffie–Hellman 金鑰交換都仰賴離散對數問題的難解性。文章指出，相關安全建議對橢圓曲線要求 192 位元安全強度，對模指數 Diffie–Hellman 與 RSA 則允許 128 位元。

**「社群討論」** 有留言者轉述一項假說：NSA 可能知道足以威脅 256 位元橢圓曲線、但不足以破解 384 位元曲線的演演演算法；另一位留言者則認為，對機密與最高機密資料採用不同強度的標準，本身就是合理做法，未必代表存在已知攻擊。另有留言者指出，NSA 早知弱點的說法所引用的來源本身也將此描述為推測。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://an.dywa.ng/ecc.html">Did AI rediscover a cryptographic attack NSA had known since 2015 ?</a></li>

</ul>
</details>

**標籤**: `#cryptography`, `#elliptic-curve-cryptography`, `#artificial-intelligence`, `#security`

---

<a id="item-tech-news-6"></a>
### [CleanYourTV 協助移除 Android TV 和 Google TV 廣告](https://cleanyour.tv/) ⭐️ 6.0/10

CleanYourTV 旨在協助 Android TV 和 Google TV 使用者移除廣告及多餘的預載軟體。現有資料未說明其具體方法或實際效果。

hackernews · kls0e · 12月4日 15:44 · [社群討論](https://news.ycombinator.com/item?id=50762368)

**「背景」** Android Debug Bridge（ADB）是從其他裝置管理及偵錯 Android 裝置的工具；透過 Wi-Fi 使用時，通常需要先在電視上啟用無線偵錯。

**「社群討論」** 一名留言者表示，Google TV 的「僅限應用程式模式」能達成大部分類似效果，可從設定中的個人檔案啟用；這項說法未經獨立驗證。另一名留言者分享，曾透過 Tailscale 從雲端 Linux 虛擬機器以 ADB 自訂 Google TV Streamer，並非在描述 CleanYourTV 的使用方式。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://macstripe.com/en/blog/articles/cleanyourtv-android-google-tv-remove-ads-bloatware/cleanyourtv-android-google-tv-remove-ads-bloatware.html">What Can CleanYourTV Do? Clean Android TV and Google TV Ads ...</a></li>
<li><a href="https://hauntystech.com/blog/clean-your-tv-remove-ads-bloatware-android-tv/">Clean Your TV : How to Remove Ads &amp; Bloatware From Android TV</a></li>

</ul>
</details>

**標籤**: `#Android TV`, `#Google TV`, `#ADB`, `#Device customization`

---

<a id="item-tech-news-7"></a>
### [Claude 仍受舊式越獄手法影響](https://spectrum.ieee.org/anthropic-ipo-security) ⭐️ 6.0/10

報導指出，Claude 仍可能受到舊式越獄手法影響，產生原本應拒絕的回應。現有資料未提供具體手法、受影響的模型版本或測試方式。

hackernews · speckx · 12月4日 18:03 · [社群討論](https://news.ycombinator.com/item?id=50764475)

**「背景」** 大型語言模型的「越獄」是指透過特製提示，誘使模型繞過安全限制，回應原本可能拒絕的要求。

**「社群討論」** 有留言者質疑，接受任意輸入的模型是否可能始終拒絕所有違反安全規則的要求。另一位留言者認為，開發者應假設模型終究會被欺騙，並在模型之外設定核准等安全機制。

**標籤**: `#LLM security`, `#jailbreaks`, `#Claude`, `#AI safety`

---

<a id="item-tech-news-8"></a>
### [eMudhra d=4 私鑰搜尋：作者稱幾乎找到金鑰](https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html) ⭐️ 6.0/10

文章標題描述了一次針對 eMudhra d=4 私鑰的搜尋，作者稱自己幾乎找到了該金鑰。由於未提供文章內文，無法確認搜尋方法、最終結果或安全影響。

hackernews · hannob · 12月4日 09:15 · [社群討論](https://news.ycombinator.com/item?id=50758376)

**「背景」** 橢圓曲線密碼學的公鑰由私鑰數值與已知基點相乘產生；若私鑰數值過小，攻擊者可能透過測試候選值並比對公鑰來找出私鑰。作者提到，曾有人提議檢查這類小數值私鑰。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html">How I almost found the eMudhra d = 4 Private Key - Hanno&#x27;s blog</a></li>

</ul>
</details>

**標籤**: `#cryptanalysis`, `#ECDSA`, `#private keys`, `#eMudhra`

---

<a id="item-tech-news-9"></a>
### [以 Actor 模型構想無執行緒作業系統](https://www.timdbg.com/posts/dbgos-actor-model/) ⭐️ 6.0/10

一篇文章探討以 Actor 模型設計不使用執行緒的作業系統。由於未提供文章全文，目前無法評估其具體實作或技術新意。

hackernews · ingve · 12月4日 09:34 · [社群討論](https://news.ycombinator.com/item?id=50758542)

**「背景」** Actor 模型是一種並行運算模型，讓各個 actor 透過傳遞訊息協作，並將資料分隔管理。相較之下，傳統執行緒可以共用記憶體，通常需要鎖等機制協調存取。

**「社群討論」** 有讀者質疑 Actor 系統的非阻塞特性：單向訊息傳送可以不阻塞，但在其上加入遠端程式呼叫等互動方式時，仍可能面臨等待問題。另一位讀者提出，可透過訊息傳遞時轉移物件所有權，避免複製記憶體並限制同時寫入；但未確認文章中的作業系統是否採用此方法。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.timdbg.com/posts/dbgos-actor-model/">An OS with no threads - The Actor Model // TimDbg</a></li>

</ul>
</details>

**標籤**: `#operating systems`, `#actor model`, `#concurrency`, `#message passing`

---

<a id="item-tech-news-10"></a>
### [開放權重模型與專有模型的差距](https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html) ⭐️ 6.0/10

一篇文章探討開放權重模型與專有模型之間的差距。由於未提供文章內容，無法確認其比較方法、結論或所稱的落後時間。

hackernews · ModelForge · 12月3日 16:22 · [社群討論](https://news.ycombinator.com/item?id=50748168)

**「背景」** 開放權重模型公開經訓練的引數，使用者通常可以自行部署；專有模型的權重則通常不公開。比較兩者的「落後時間」時，可以觀察開放權重模型隔了多久才達到先前領先模型的基準測試分數。

**「社群討論」** 有留言者認為，基準分數排名不等於實際效用，兩年前的模型在適當防護下仍能勝任部分任務。另一位留言者表示，自己透過美國供應商使用 Deepseek Flash 1017，搭配快取命中時每美元可取得 1 億個 token；這是個人使用經驗，並非經獨立驗證的價格比較。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html">How Far Behind Are Open - Weight Models? | Sebastian Raschka, PhD</a></li>

</ul>
</details>

**標籤**: `#open-weight models`, `#proprietary AI`, `#model benchmarks`, `#AI research`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d05","frontiers":{"GitHub":"2026\u002d12\u002d04T20:31:17+00:00","Hacker News":"2026\u002d12\u002d04T20:31:17+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d04T20:31:17+00:00","RSS/Simon Willison":"2026\u002d12\u002d04T20:31:17+00:00","Telegram":"2026\u002d12\u002d04T20:31:17+00:00"},"recent":{"03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d04T20:31:17+00:00","previous_cutoff":"bootstrap","retry_floor":"none","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"empty","until":"2026\u002d12\u002d04T20:31:17+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d04T20:31:17+00:00","previous_cutoff":"bootstrap","retry_floor":"none","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"success","until":"2026\u002d12\u002d04T20:31:17+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d04T20:31:17+00:00","previous_cutoff":"bootstrap","retry_floor":"none","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"empty","until":"2026\u002d12\u002d04T20:31:17+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d04T20:31:17+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d04T20:31:17+00:00","previous_cutoff":"bootstrap","retry_floor":"none","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"success","until":"2026\u002d12\u002d04T20:31:17+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d04T20:31:17+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d04T20:31:17+00:00","previous_cutoff":"bootstrap","retry_floor":"none","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"success","until":"2026\u002d12\u002d04T20:31:17+00:00"}},"until":"2026\u002d12\u002d04T20:31:17+00:00"} -->
