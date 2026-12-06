# Horizon 每日快遞 - 2026-12-07

> 從 32 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [OpenSSH 加入 ML-DSA-87／ECDSA P-384 複合簽章支援](#item-tech-news-1) ⭐️ 8.0/10
2. [Hy4 與 HyProver 的數學解題報告](#item-tech-news-2) ⭐️ 7.0/10
3. [Anthropic 與 OpenAI 稱發現加密弱點，提前遷移後量子密碼](#item-tech-news-3) ⭐️ 7.0/10
4. [天問二號完成小行星 2016 HO3 首次取樣](#item-tech-news-4) ⭐️ 7.0/10
5. [中國公安部：逾六成受檢 AI 企業訓練資料環節有問題](#item-tech-news-5) ⭐️ 7.0/10
6. [貼文稱 OpenAI 30 億美元廣告年化收入僅基於單日資料](#item-tech-news-6) ⭐️ 6.0/10
7. [AI 代理記憶：原始紀錄與加工記憶之爭](#item-tech-news-7) ⭐️ 6.0/10
8. [ESA 公佈 Gaia 20 億顆恆星星圖](#item-tech-news-8) ⭐️ 6.0/10
9. [OpenBridge：面向工業介面的設計系統](#item-tech-news-9) ⭐️ 6.0/10
10. [本地模型已能勝任部分任務](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [OpenSSH 加入 ML-DSA-87／ECDSA P-384 複合簽章支援](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94) ⭐️ 8.0/10

OpenSSH Portable 的一項程式碼提交加入了 ML-DSA-87 與 ECDSA P-384 複合簽章的支援，結合後量子與傳統數位簽章技術。現有資訊未說明這項功能何時會隨正式版本發布或部署。

hackernews · weeha · 12月6日 05:37 · [社群討論](https://news.ycombinator.com/item?id=50781297)

**「背景」** 數位簽章可用來驗證身分及資料是否遭到竄改。這種複合簽章結合抗量子演演演算法 ML-DSA-87 與傳統的 ECDSA P-384，驗證時兩種簽章都必須透過。

**「社群討論」** 有留言者擔心多個專案同時進行密碼技術變更，可能增加實作出錯的風險；也有使用者詢問 Ubuntu LTS 何時會提供包含這項功能的 OpenSSH 版本，但討論中沒有確定答案。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://dzen.ru/b/axUttPRvrBHtPz8y">OpenSSH добавил гибридную подпись ML - DSA - 87 и ECDSA P - 384 ...</a></li>

</ul>
</details>

**標籤**: `#OpenSSH`, `#post-quantum cryptography`, `#digital signatures`, `#security`

---

<a id="item-tech-news-2"></a>
### [Hy4 與 HyProver 的數學解題報告](https://hy.tencent.ai/research/hymath?langVersion=en) ⭐️ 7.0/10

騰訊一篇研究文章探討以開源模型協助數學研究。一位留言者稱，騰訊系統解出了 140 道開放基準題中的 65 道：Hy4 單獨解出 52 道，搭配多代理定理證明系統 HyProver 後再解出 13 道。由於未提供文章內文，這些數字和評測方法目前無法核實。

hackernews · iamjs · 12月6日 16:04 · [社群討論](https://news.ycombinator.com/item?id=50784883)

**「背景」** Lean 是一套證明助理，可檢查以形式化語言撰寫的數學證明。模型可以利用 Lean 的檢查回饋，反覆嘗試和修正證明。

**「社群討論」** 一位留言者認為，Lean 提供的試錯回饋與可投入的運算資源，可能比模型本身更關鍵；這是其看法，並非已證實的結論。另一位留言者詢問題目的難度與重要性，但現有資訊不足以判斷。

**標籤**: `#AI for mathematics`, `#open-source models`, `#automated theorem proving`, `#Lean`

---

<a id="item-tech-news-3"></a>
### [Anthropic 與 OpenAI 稱發現加密弱點，提前遷移後量子密碼](https://www.anthropic.com/news/joint-statement-cryptography) ⭐️ 7.0/10

Anthropic 與 OpenAI 表示，兩家公司研究人員在測試未發布模型時，各自發現部分保護網際網路的加密技術存在長期未被察覺的數學弱點。兩家公司稱，這些弱點不影響美國國家標準暨技術研究院（NIST）的後量子密碼標準，也不對公眾構成立即威脅；相關發現已通報美國政府，但不公開發現方法及相關時間表。兩家公司計畫將自身系統遷移至後量子密碼的期限提前到 2027 年上半年，關鍵系統則更早完成；來源未列出受影響的演演演算法或技術證據，相關主張也未獲獨立驗證。

telegram · zaihuapd · 12月6日 01:12

**「背景」** 後量子密碼是為抵禦量子電腦攻擊而設計的密碼技術。Horizon 12 月 4 日的日報曾報導，Anthropic、OpenAI 等八家科技公司共同支援加快採用美國國家標準暨技術研究院（NIST）的後量子密碼標準；當時的報導未列出這兩家公司自身系統的遷移期限。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.anthropic.com/news/joint-statement-post-quantum-cryptography">2026-12-04 — Eight Tech Companies Endorse Faster Post-Quantum Migration</a></li>

</ul>
</details>

**標籤**: `#cryptography`, `#post-quantum-security`, `#AI-research`, `#internet-security`

---

<a id="item-tech-news-4"></a>
### [天問二號完成小行星 2016 HO3 首次取樣](https://www.globaltimes.cn/page/202612/1375665.shtml) ⭐️ 7.0/10

中國國家航天局表示，天問二號已成功取得小行星 2016 HO3 的首次樣本。探測器從距表面 30 公尺處自主對準取樣區，垂直下降並於 11 時 59 分觸地，取樣後順利升空。天問二號計畫繼續取樣與科學探測，並於 2027 年 4 月啟程返回地球。

telegram · zaihuapd · 12月6日 07:39

**「任務背景」** 天問二號自 2026 年 7 月 1 日與小行星 2016 HO3 會合以來，已取得高解析度影像、光譜及熱輻射資料。

**「後續探測」** 2016 HO3 是迄今最小的取樣目標天體。天問二號自 2026 年 7 月 1 日與其交會以來，已取得高解析度影像、光譜及熱輻射資料。

**標籤**: `#space exploration`, `#robotics`, `#autonomous systems`, `#asteroid sampling`

---

<a id="item-tech-news-5"></a>
### [中國公安部：逾六成受檢 AI 企業訓練資料環節有問題](https://mp.weixin.qq.com/s/fdZUBgsiKn0VWarOst-XnA) ⭐️ 7.0/10

中國公安部網安局表示，2026 年對已備案登記的 AI 大模型及服務進行監督檢查，發現超過六成受檢企業在訓練資料來源、標註或使用等環節存在問題，另有 200 多款人工智慧服務未落實網路安全等級保護制度。該局指出，底層大模型完成備案不代表呼叫方獲得合規豁免；應用層向公眾提供服務時，仍須獨立完成登記與安全評估。報導未提供檢查樣本、方法或具體問題。

telegram · zaihuapd · 12月6日 08:43

**「背景」** 大模型訓練可能涉及資料蒐集與標註；應用程式則可透過呼叫既有大模型提供服務，不一定自行訓練底層模型。

**標籤**: `#人工智慧監管`, `#大模型`, `#訓練資料`, `#網路安全合規`

---

<a id="item-tech-news-6"></a>
### [貼文稱 OpenAI 30 億美元廣告年化收入僅基於單日資料](https://twitter.com/ns123abc/status/2128911006709457268) ⭐️ 6.0/10

一則社群貼文聲稱，OpenAI 財務長透露，該公司 30 億美元的廣告年化收入數字是根據單日收入推算。年化數字不等於已實現的全年收入；提供的資料也無法獨立確認完整發言脈絡。

hackernews · Noaidi · 12月6日 14:46 · [社群討論](https://news.ycombinator.com/item?id=50784182)

**「什麼是年化營收」** 年化營收是將某段期間的收入按相同速度推算為全年數字，並非已實現的全年收入。這次推算所用的單日是網購促銷日 Cyber Monday；單日銷售表現不一定能代表全年節奏。

**「社群討論」** 一名留言者表示，完整影片中財務長已明確說明數字僅基於一天，且短期內不預期收入會保持穩定，因此認為貼文標題可能暗示了不存在的隱瞞。其他留言則質疑以單日資料年化的代表性。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://officechai.com/ai/openais-3-billion-ads-run-rate-is-calculated-by-annualizing-a-single-days-sales-on-cyber-monday-reveals-cfo-sarah-friar/">OpenAI&#x27;s $3 Billion Ads Run Rate Is Calculated By Annualizing ...</a></li>
<li><a href="https://explainx.ai/blog/chatgpt-ads-3-billion-cyber-monday-run-rate-openai-cfo-december-2026">ChatGPT Ads $3B Run Rate: One Cyber Monday Day Explained ...</a></li>

</ul>
</details>

**標籤**: `#OpenAI`, `#AI industry`, `#advertising`, `#revenue metrics`

---

<a id="item-tech-news-7"></a>
### [AI 代理記憶：原始紀錄與加工記憶之爭](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) ⭐️ 6.0/10

文章探討 AI 代理應保留原始事件紀錄，還是先將紀錄加工成記憶。一名留言者將文中主張描述為：對先進模型而言，事件處理不比原始紀錄有優勢；但由於未提供文章內容或實驗方法，無法核實結果及其適用範圍。

hackernews · tosh · 12月6日 00:06 · [社群討論](https://news.ycombinator.com/item?id=50779419)

**「背景」** AI 代理的記憶可以保留互動事件日誌，讓模型日後透過全文檢索或 SQL 查詢；另一種做法是先將事件整理成維基式記憶，再供模型使用。兩者的差異之一，是保留原始資訊，還是事先加工資訊。

**「社群討論」** 文章作者在留言中認為，記憶的作用是利用互動經驗更新對世界及使用者偏好的理解，以降低未來的不確定性。其他留言者則質疑實驗結果能否普遍適用，並指出簡化的記憶系統若未記錄陳述的時間或適用範圍，可能導致代理錯誤概括。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://listedarticles.com/articles/the-bitter-lesson-for-agent-memory">The bitter lesson for agent memory - Listed Articles</a></li>

</ul>
</details>

**標籤**: `#AI agents`, `#agent memory`, `#large language models`, `#information preservation`

---

<a id="item-tech-news-8"></a>
### [ESA 公佈 Gaia 20 億顆恆星星圖](https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond) ⭐️ 6.0/10

歐洲太空總署（ESA）公佈 Gaia 星圖，涵蓋銀河系及其外約 20 億顆恆星。現有資料未說明這次公佈的觀測細節或資料取得方式。

hackernews · rexbee · 12月6日 02:14 · [社群討論](https://news.ycombinator.com/item?id=50780204)

**「背景」** Gaia 是歐洲太空總署用來繪製銀河系地圖的任務，任務歷時 11 年；此次公開的資料包含約一半的任務觀測紀錄。

**「使用影響」** 研究人員與星圖開發者可透過 Gaia ESA Archive 或合作資料中心取得資料或其子集，不必自行儲存全部超過 400 TB 的新資料。

**「社群討論」** 一名開發者表示，計畫在 Teskooano 星圖中使用 Gaia 資料，初版涵蓋地球周圍 150 秒差距、超過 140 萬顆恆星。不過，合併 ESA 雙星表時發現程式錯誤，因此資料仍在重新處理。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.esa.int/directorates/about-us/directorates/science">Charting the cosmos, understanding our origins. Discover the ESA...</a></li>
<li><a href="https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond">Gaia unveils two-billion-star map of our galaxy and beyond</a></li>
<li><a href="https://www.cosmos.esa.int/web/gaia/dr4">COSMOS Gaia DR4 content - Gaia - Cosmos - cosmos.esa.int</a></li>

</ul>
</details>

**標籤**: `#astronomy`, `#scientific-data`, `#star-mapping`

---

<a id="item-tech-news-9"></a>
### [OpenBridge：面向工業介面的設計系統](https://www.openbridge.no/) ⭐️ 6.0/10

OpenBridge 是一套工業介面設計系統，涵蓋船舶艦橋等使用情境。有留言指出，該系統以 Lit 建置；另有留言引用其網站說明，稱設計參照 IEC 62288、國際海事組織指引及 DNV 船級規範。

hackernews · starkparker · 12月5日 21:31 · [社群討論](https://news.ycombinator.com/item?id=50778049)

**「背景」** 設計系統透過共用的介面元件與設計規範，協助不同應用維持一致的操作方式。OpenBridge 的設計基礎包括海事法規和以人為中心的原則。

**「社群討論」** 針對低對比配色的批評，一位留言者認為，船舶夜間航行時需要保持艦橋昏暗，才能看清船外環境。另有留言者反映網站在手機上出現選單重疊、下拉選單開啟時背景仍可捲動等問題。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://www.openbridge.no/">OpenBridge | Industrial User Interface design system</a></li>
<li><a href="https://www.openbridge.no/about-openbridge">About OpenBridge | Explore maritime UI standards — OpenBridge</a></li>

</ul>
</details>

**標籤**: `#industrial UI`, `#design systems`, `#maritime`, `#Lit`, `#usability`

---

<a id="item-tech-news-10"></a>
### [本地模型已能勝任部分任務](https://www.potluria.com/blog/local-models-are-good-enough-now) ⭐️ 6.0/10

文章主張，本地模型現在已足以處理部分使用者的任務。不過，提供的資料沒有文章原文，也沒有可供核對的評測細節，因此無法判斷這項主張的適用範圍。

hackernews · potluri · 12月6日 12:32 · [社群討論](https://news.ycombinator.com/item?id=50783316)

**「背景」** 本地模型在使用者自己的裝置上執行推論，而非將請求送至雲端服務；開放權重模型則讓使用者能自行下載與部署。量化可降低模型權重的數值精度與記憶體需求，但可能影響輸出品質。

**「社群討論」** Aurornis 認為，Qwen3.8-27B 能解決幾乎所有任務的經驗並不普遍，並表示該模型在自己的使用經驗中平均表現與 Haiku 互有勝負。charleslmunger 則回報，在遊戲用電腦上以 strata 執行 3 位元量化的 Qwen 3.8 Flash Next，可達每秒 77 個 token；alexhans 建議依實際需求自行建立評測，判斷模型是否夠用。

**標籤**: `#local LLMs`, `#open-weight models`, `#inference`, `#model evaluation`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d07","frontiers":{"GitHub":"2026\u002d12\u002d06T20:31:18+00:00","Hacker News":"2026\u002d12\u002d06T20:31:18+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d06T20:31:18+00:00","RSS/Simon Willison":"2026\u002d12\u002d06T20:31:18+00:00","Telegram":"2026\u002d12\u002d06T20:31:18+00:00"},"recent":{"03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d05T20:31:11+00:00","retry_floor":"none","since":"2026\u002d12\u002d05T20:21:11+00:00","status":"empty","until":"2026\u002d12\u002d06T20:31:18+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d05T20:31:11+00:00","retry_floor":"none","since":"2026\u002d12\u002d05T20:21:11+00:00","status":"success","until":"2026\u002d12\u002d06T20:31:18+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d05T20:31:11+00:00","retry_floor":"none","since":"2026\u002d12\u002d05T20:21:11+00:00","status":"empty","until":"2026\u002d12\u002d06T20:31:18+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d06T20:31:18+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d05T20:31:11+00:00","retry_floor":"none","since":"2026\u002d12\u002d05T20:21:11+00:00","status":"success","until":"2026\u002d12\u002d06T20:31:18+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d06T20:31:18+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d06T20:31:18+00:00","previous_cutoff":"2026\u002d12\u002d05T20:31:11+00:00","retry_floor":"none","since":"2026\u002d12\u002d05T20:21:11+00:00","status":"success","until":"2026\u002d12\u002d06T20:31:18+00:00"}},"until":"2026\u002d12\u002d06T20:31:18+00:00"} -->
