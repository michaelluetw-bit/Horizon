# Horizon 每日快遞 - 2026-12-10

> 從 32 條內容中篩選出 10 條重要資訊。

---

**科技新聞**
1. [HashiCorp 發現 HCP Terraform 遭未授權存取](#item-tech-news-1) ⭐️ 8.0/10
2. [歐盟將 AWS 與 Azure 列為 DMA 守門人](#item-tech-news-2) ⭐️ 8.0/10
3. [Anneal 使用 Lean 4 驗證 Rust 程式](#item-tech-news-3) ⭐️ 7.0/10
4. [dbshare.town 透過 AT Protocol 分享 SQLite 資料庫](#item-tech-news-4) ⭐️ 7.0/10
5. [Earshot 將語音轉文字模型帶進手機瀏覽器](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenRouter：智慧體佔平臺 Token 用量 79%](#item-tech-news-6) ⭐️ 7.0/10
7. [Fake Location 1.5.2 被指含遠端執行命令機制](#item-tech-news-7) ⭐️ 7.0/10
8. [OpenWrt 縮短安全支援期](#item-tech-news-8) ⭐️ 7.0/10
9. [手機 NAND 合約價近兩年首跌](#item-tech-news-9) ⭐️ 7.0/10
10. [文章呼籲勿讓 NSA 選定網際網路安全標準](#item-tech-news-10) ⭐️ 6.0/10

---

## 科技新聞

<a id="item-tech-news-1"></a>
### [HashiCorp 發現 HCP Terraform 遭未授權存取](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844) ⭐️ 8.0/10

HashiCorp 表示已發現對 HCP Terraform 的未授權存取。現有資訊未說明存取範圍，也無法確認客戶儲存的機密資料是否外洩。

hackernews · jbrunclik · 12月9日 17:01 · [社群討論](https://news.ycombinator.com/item?id=50825254)

**「事件背景」** HashiCorp 在先前的安全公告中表示，12 月 5 日發現其持續整合（CI）系統可能有惡意活動，隨後展開調查並採取圍堵措施。

**「社群討論」** 一名使用者詢問，儲存在 Terraform 變數中的機密及 OIDC 信任連線是否面臨風險，並表示現有說明似乎較聚焦於已發布套件的供應鏈風險。一名使用者則表示，其團隊已輪換存放在 HCP 中、對 Azure 環境具有高度許可權的機密。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems/78844">HCSEC - 2026 - 64 - Security Update Regarding HashiCorp CI Systems</a></li>

</ul>
</details>

**標籤**: `#HCP Terraform`, `#Security incident`, `#Cloud infrastructure`, `#Secrets management`

---

<a id="item-tech-news-2"></a>
### [歐盟將 AWS 與 Azure 列為 DMA 守門人](https://www.cnbc.com/2026/12/08/amazon-microsoft-eu-tech-gatekeeper-rules.html) ⭐️ 8.0/10

歐盟委員會於 12 月 8 日將亞馬遜 AWS 與微軟 Azure 列為《數位市場法》（DMA）下的「守門人」，要求兩家在六個月內合規；委員會曾於 6 月初步認定兩者應受該法約束。歐盟表示，這兩家是歐洲最大的雲端服務商，企業對其依賴程度高，難以轉向其他供應商。亞馬遜稱這項認定在事實與法律上均有錯誤，將向歐盟法院上訴；微軟則認為監管機關忽視了 Google Cloud 和 Gemini 日益增強的實力。

telegram · zaihuapd · 12月9日 02:53

**「背景」** 歐盟《數位市場法》對被指定為「守門人」的大型數位服務業者訂有合規義務。歐盟執委會今年 6 月已初步認定 AWS 與 Azure 應受該法規範，如今進一步作出正式指定。

<details><summary>參考連結</summary>
<ul>
<li>Commission reaches preliminary position that Amazon&#x27;s and Microsoft&#x27;s market leading cloud services should be designated under the DMA | Shaping Europe’s digital future</li>

</ul>
</details>

**標籤**: `#雲端計算`, `#數字市場法`, `#AWS`, `#Microsoft Azure`, `#歐盟監管`

---

<a id="item-tech-news-3"></a>
### [Anneal 使用 Lean 4 驗證 Rust 程式](https://github.com/google/anneal) ⭐️ 7.0/10

Anneal 是一個使用 Lean 4 對 Rust 程式進行形式驗證的專案。社群留言引述的專案說明指出，目前版本為 alpha，規格需寫在獨立的 Lean 模組中；直接在 Rust 程式碼中撰寫規格的語法仍在開發路線圖上。

hackernews · droidjj · 12月9日 03:30 · [社群討論](https://news.ycombinator.com/item?id=50818064)

**「背景」** Rust 編譯器會檢查安全 Rust 的記憶體安全，但使用 unsafe 程式碼時，開發者仍須確保不會發生未定義行為。Lean 4 是可用來建立及檢查形式化證明的工具。

**「社群討論」** 一位留言者關注未來的內嵌規格語法將要求程式設計師提供哪些內容，例如前後條件或迴圈不變數。另一位使用者詢問 Anneal 與另一套 Rust 驗證框架 Aeneas 的差異，但提供的留言中沒有比較結果。

<details><summary>參考連結</summary>
<ul>
<li><a href="https://github.com/google/anneal">GitHub - google / anneal : Formal verification for Rust programs in...</a></li>
<li><a href="https://proofs.rs/blog/how-google-s-zerocopy-project-uses-lean-miri-to-verify-unsafe-rust/">How Google &#x27;s Anneal Uses lean -miri to Validate Its Rust Semantics</a></li>

</ul>
</details>

**標籤**: `#Rust`, `#Lean 4`, `#formal verification`, `#developer tools`

---

<a id="item-tech-news-4"></a>
### [dbshare.town 透過 AT Protocol 分享 SQLite 資料庫](https://simonwillison.net/2026/Dec/9/dbshare-town/) ⭐️ 7.0/10

Alex Garcia 推出的 dbshare.town 讓使用者以 AT Protocol 帳號分享 SQLite 資料庫；公開資料庫檔案直接存放在使用者自己的個人資料伺服器（PDS），而非 dbshare.town。平臺也透過 Spaces 支援私人資料庫。使用者可探索他人發布的資料庫，並在瀏覽器中開啟或下載公開檔案。

rss · Simon Willison · 12月9日 04:01

**「背景」** AT Protocol 常用於 Bluesky 的社群貼文、圖片和影片，但其 PDS 也能儲存其他型別的檔案。Spaces 是 PDS 中可控制存取許可權的名稱空間，預設為私人，並可授權特定使用者或群組存取；該機制於 12 月 1 日進入公開測試。

**「使用者影響」** 作者測試發現，Bluesky 的 PDS 允許跨來源讀取，因此 Datasette Lite 等瀏覽器端工具可直接開啟其中的公開資料庫。登入 dbshare.town 時，使用者也應留意其要求的 Spaces 許可權，包括讀取自己的資料、寫入及管理。

**標籤**: `#SQLite`, `#AT Protocol`, `#database sharing`, `#decentralized systems`

---

<a id="item-tech-news-5"></a>
### [Earshot 將語音轉文字模型帶進手機瀏覽器](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 7.0/10

Robert Wittams 藉助 Opus 5.5，將 Cohere Transcribe 2 Nano 模型轉為 ONNX 格式並量化至 4 位元，大小從 933 MB 縮減至約 290 MB，並推出瀏覽器示範 Earshot。Simon Willison 表示，他在 iPhone 的 Mobile Safari 上成功執行即時語音轉文字；來源未評估其他裝置的效能或辨識準確度。

rss · Simon Willison · 12月8日 22:38

**「背景」** Simon Willison 先前已在 Mac 上以 Cohere Transcript 2 Nano 進行即時轉錄，但原模型大小達 933 MB，他原本認為不適合在瀏覽器的 WebAssembly 環境中執行。

**「影響」** 使用者可透過 Hugging Face Spaces 上的示範，在裝置端執行語音轉文字，但仍須載入約 290 MB 的模型。

**標籤**: `#speech-to-text`, `#on-device-ai`, `#model-quantization`, `#onnx`, `#browser-ml`

---

<a id="item-tech-news-6"></a>
### [OpenRouter：智慧體佔平臺 Token 用量 79%](https://openrouter.ai/state-of-ai/2026) ⭐️ 7.0/10

OpenRouter 年度報告稱，平臺在 2026 年 11 月最後一個完整週處理了 250 兆個 token，高於 2025 年 12 月 1 日當週的 5.4 兆個。報告將智慧體列為用量成長的首要原因：智慧體 API 金鑰傳送的 token 佔比，從 2025 年 12 月的 19% 升至 2026 年 11 月的 79%。開放權重模型的 token 份額則從 2025 年 12 月 1 日當週的 31%，升至 2026 年 11 月 23 日當週的 78%。這些資料僅涵蓋 OpenRouter 平臺，不能直接代表整個產業。

telegram · zaihuapd · 12月9日 04:11

**「背景」** Token 是模型處理文字的基本單位，不一定等同於一個字或單詞。開放權重模型公開模型引數；AI 智慧代理則可透過 API 執行多步驟任務，而不只是回應單次提問。

**標籤**: `#OpenRouter`, `#大語言模型`, `#AI 智慧體`, `#開放權重模型`, `#API 用量`

---

<a id="item-tech-news-7"></a>
### [Fake Location 1.5.2 被指含遠端執行命令機制](https://github.com/tyldx/fakelocation-rce-disclosure) ⭐️ 7.0/10

獨立逆向分析者指出，Android 虛擬定位工具 Fake Location 1.5.2 的 Google Play 版與官網版都包含隱藏機制：收到伺服器特定指令後，會在背景執行 shell 命令，且不會提示使用者。分析者也稱，應用程式會下載並載入未經數位簽章驗證的遠端程式碼。目前僅確認客戶端存在這些機制，未發現實際下發惡意指令的紀錄。

telegram · zaihuapd · 12月9日 09:03

**「背景」** Root 許可權讓 Android 應用程式能以較高許可權操作裝置；若應用程式執行外部指令，指令也可能取得這些許可權。數位簽章驗證則可用來確認下載程式碼的來源與完整性。

**「使用者影響」** 若伺服器遭濫用，已取得永久 Root 許可權的應用程式可能讓裝置面臨遠端接管風險。分析者建議已安裝的使用者撤銷 Root 授權並解除安裝。

**標籤**: `#安卓安全`, `#遠端命令執行`, `#Root 許可權`, `#逆向工程`

---

<a id="item-tech-news-8"></a>
### [OpenWrt 縮短安全支援期](https://www.theregister.com/security/2026/12/09/openwrt-shrinks-security-support-window-citing-its-small-and-part-time-team/5315472) ⭐️ 7.0/10

OpenWrt 調整安全支援政策，每個主要版本只支援到下一個主要版本發布為止。目前僅 25.12 版獲得修補，下一個主要版本預計於 2027 年 2 月發布。維護者 Hauke Mehrtens 表示，版本發布由少數志願者利用業餘時間負責，縮短支援期可讓團隊集中資源維護當前版本。

telegram · zaihuapd · 12月9日 09:50

**「原有政策」** 此前，OpenWrt 每個主要版本至少獲得一年支援，且支援不得早於下一個主要版本發布後六個月結束。

**「使用者影響」** 使用者應確認裝置是否支援下一個主要版本，並提早規劃升級，以免舊版停止獲得安全修補。

**標籤**: `#OpenWrt`, `#安全更新`, `#開源維護`, `#路由器`

---

<a id="item-tech-news-9"></a>
### [手機 NAND 合約價近兩年首跌](https://www.bloomberg.com/news/articles/2026-12-08/cracks-emerge-in-memory-supercycle-after-threats-to-ai-demand) ⭐️ 7.0/10

彭博社報導，11 月智慧型手機用 NAND 快閃記憶體合約價近兩年來首次下跌，伺服器記憶體價格也趨於平穩，為 AI 帶動的記憶體漲價週期帶來變數。伯恩斯坦分析師預測，記憶體價格可能在一年內見頂，NAND 價格則可能在半年內開始下跌；報導未提供具體價格或跌幅。自 10 月以來，三星、SK 海力士與美光的合計市值減少近 9,600 億美元。

telegram · zaihuapd · 12月9日 13:37

**「背景」** NAND 快閃記憶體用於儲存手機等裝置的資料，與伺服器運算時使用的 DRAM 不同。記憶體產業過去經歷多次價格漲跌迴圈；市場此前預期 AI 需求能改變這種週期性。

**標籤**: `#儲存晶片`, `#NAND 快閃記憶體`, `#AI 基礎設施`, `#半導體市場`

---

<a id="item-tech-news-10"></a>
### [文章呼籲勿讓 NSA 選定網際網路安全標準](https://soghoian.net/blog/internet-needs-new-locks/) ⭐️ 6.0/10

這篇文章呼籲不要讓美國國家安全域性（NSA）選定網際網路的新安全標準。由於未提供文章內文，無法確認作者提出的具體標準、替代方案或技術主張。

hackernews · charlieok · 12月9日 18:16 · [社群討論](https://news.ycombinator.com/item?id=50826306)

**「背景」** 後量子密碼學旨在設計能抵禦量子電腦攻擊的加密與數位簽章演演演算法，因為部分現行公鑰演演演算法可能受到足夠強大的量子電腦威脅。

**「社群討論」** 有留言者質疑作者是否具備獨立密碼學專業，並詢問是否有獨立專家提出不同於 NSA 推薦的方案。另一位留言者則詢問 Let’s Encrypt 是否已提供相關選項；這項相容性問題在所附討論中未獲確認。

**標籤**: `#cryptography`, `#internet-security`, `#standards`, `#post-quantum-cryptography`

---

<!-- horizon-collection-v1: {"edition":"2026\u002d12\u002d10","frontiers":{"GitHub":"2026\u002d12\u002d09T20:31:17+00:00","Hacker News":"2026\u002d12\u002d09T20:31:17+00:00","RSS/GitHub Trending \u002d Daily":"2026\u002d12\u002d09T20:31:17+00:00","RSS/Simon Willison":"2026\u002d12\u002d09T20:31:17+00:00","Telegram":"2026\u002d12\u002d09T20:31:17+00:00"},"recent":{"009ad2db95ef5b379d6f20a7189d2345ef08242464a967529a166217d1c62960":"2026\u002d12\u002d09T20:31:17+00:00","03ed61e3f5d77929cc0f24614b79fcf04899538cbec0c6668535a6edba045c9d":"2026\u002d12\u002d04T20:31:17+00:00","063175dc334d81c86a6d3beaa83e478a92f0976cfc3fbc9bdfbd65c9f885a9d5":"2026\u002d12\u002d07T20:31:26+00:00","06f0b5e1656dc94646ff3f7c12c4b67371758c6592e35f92be3eb89c188c0481":"2026\u002d12\u002d08T20:31:23+00:00","0b4cd0ca1e493d4083ed8c123d0a59dd6434056877f4df96346217c3b1d288be":"2026\u002d12\u002d08T20:31:23+00:00","0da7cf5fbe793a5ac5373171d36ff74328f7ef433ef7f30cf93ea1a049747712":"2026\u002d12\u002d07T20:31:26+00:00","0e4a5cdedfb11f04c390f855e07c3dc7e68d94e5cb72eddd1a8b416a15dd94b5":"2026\u002d12\u002d04T20:31:17+00:00","0feedd7ee0d86dab614a11dac4b65b388e1bb972162a1e78668f5adb89a0854a":"2026\u002d12\u002d05T20:31:11+00:00","17a0d8db986da42bc5644e0eced9b5e0ef641c1a7593a50263553a8ee5963582":"2026\u002d12\u002d05T20:31:11+00:00","1f083e2cc50c52781a210f06eadf43d561f0704a09f25d550a3d939e8f722a98":"2026\u002d12\u002d09T20:31:17+00:00","1f14e55da45bb6b4690c0f66a3c613f176b23be4b466de02e64e18d0b1481ccc":"2026\u002d12\u002d08T20:31:23+00:00","1fb111fd5c341b30c63763251c754537fe81807f5b3954aff5897b261314fe81":"2026\u002d12\u002d07T20:31:26+00:00","2323c1fee240122d1ef05a5ad60f5d5368dd3688b03068e90c169aa7a6c24c88":"2026\u002d12\u002d07T20:31:26+00:00","28fe080cd58b8ab2089a1e07c90b0fd1c22649ca900fbb5e37aa3f552414c2a3":"2026\u002d12\u002d05T20:31:11+00:00","3162286ebcacad22bfa2ace6afb9efb85ffa1292fcf24cb8952bd4cae7855d54":"2026\u002d12\u002d07T20:31:26+00:00","3199abdd778d20b02a7de45d429e17a1eb7944de6037f6bd2debfb6f98883230":"2026\u002d12\u002d09T20:31:17+00:00","319af57dc25fb003958fb5bd3647b6ddd2db9b2e96e2ebc5c5595ba9af35e435":"2026\u002d12\u002d06T20:31:18+00:00","32d966d54afb850adbc6835c83380758ef377acd1a3e8b44c8fc87f7f2376083":"2026\u002d12\u002d06T20:31:18+00:00","34e9d19fa55d7c08af4c549148b63c680cfd07bc52e0a68863a0a06dd6422e5d":"2026\u002d12\u002d07T20:31:26+00:00","3509e40fc6810fb9241fc86664f058bb6a9f5c6906218cbed389ddebe6210535":"2026\u002d12\u002d09T20:31:17+00:00","392d17a161b7c70323e260841ecf7841a8dd53dff859bfe09b58b68b682d6b50":"2026\u002d12\u002d07T20:31:26+00:00","3cf69ffa9cf08473186710b17aa4c0464f77835f3d5424d0319540d02ba89048":"2026\u002d12\u002d08T20:31:23+00:00","3dd151c8c3704698318e28fa9b280ac95ab8863bcea004c036f80ccd200fadd4":"2026\u002d12\u002d06T20:31:18+00:00","40ca9a262c7bb2643436253d969b2ae560987c8c87dc65461d3f0a3b1fa0d7ad":"2026\u002d12\u002d06T20:31:18+00:00","4461ee3ca56c79c5b8a42b644b3c777f06f9048b4cdf34e5659b14c50ed6b4c3":"2026\u002d12\u002d05T20:31:11+00:00","4540f4a80d46b344fc4adeed1186560f6fb3c6e46fe54d15b877aaff2d1754eb":"2026\u002d12\u002d07T20:31:26+00:00","47259cd067e598e601d8d26bee85f0c63fb600fc3d0b2f293d1ba6a82834114f":"2026\u002d12\u002d08T20:31:23+00:00","4918cc43f59fc61ff468774cfb1e9445fcb28fab01d563c3a9ee00c4dc54a4eb":"2026\u002d12\u002d04T20:31:17+00:00","4ad44370de472bb73fe2ad0de1d76ab49b3491a98e92c62a1fbe5ce476944ca0":"2026\u002d12\u002d04T20:31:17+00:00","5263654af35bf25510fb88466f8d998a93194b1bf6c681165d8fd0dcbfde8359":"2026\u002d12\u002d05T20:31:11+00:00","52cbac0a199b29e47201f505e07f2b49f6448987bbf598a9007e330300c5789f":"2026\u002d12\u002d08T20:31:23+00:00","53acd45e67c99cec1e6817ebd191bd4a062d5bc78149d4cec992fd820c9b91e1":"2026\u002d12\u002d04T20:31:17+00:00","55accbd9991f55bb0b67c606defe6137e8087f7b860142c555e1211dc7e9d322":"2026\u002d12\u002d04T20:31:17+00:00","563099a38d1326882c862becd04dedd537d18c57611a051e1df9658e8afc1048":"2026\u002d12\u002d05T20:31:11+00:00","58ee653a819975c68791a852d367afae3ceea23ec0b77d81664b0d1f91d86f5d":"2026\u002d12\u002d04T20:31:17+00:00","5a0060c8577d79e283b2b2734bbd835e08f4e37ac1a8d1297b6a6e57d538ee6a":"2026\u002d12\u002d05T20:31:11+00:00","5b67a8956eb066658933083ecb2588a90612af687862fccb7137dac3c6ac949a":"2026\u002d12\u002d04T20:31:17+00:00","5b733ad4be815b32dd637caca9551894ccbd380b2d5ad1acb8740324d51dbad4":"2026\u002d12\u002d08T20:31:23+00:00","5c399681ec0f89c34e3cf3166696d999d5ebdce30ad3b5819d873bbefca61998":"2026\u002d12\u002d07T20:31:26+00:00","5cba86163183754f20a23f9537f47c91e833d99dcd3919257ec2058906cc8065":"2026\u002d12\u002d09T20:31:17+00:00","5cdf927609db28c7cac69b3e4145e35489943b40be7f53ec8a336ede855a3f1a":"2026\u002d12\u002d04T20:31:17+00:00","5e46c5dcef33a94ba565e8f5881e88b0cda5319f054257703d7682cb96ea39ba":"2026\u002d12\u002d08T20:31:23+00:00","609cc0bef089856a8cead09cc98262b9933adf7b088c27662f3121bca5c5d171":"2026\u002d12\u002d05T20:31:11+00:00","620b2d3e4efcac3fb94ca2a3ee404e2612432b68e2c85d779d8361fc626962c6":"2026\u002d12\u002d05T20:31:11+00:00","637daa729b969ea513c3c40e1c1f3067c8e56b645db86a4f0eaa06af19f9f8ca":"2026\u002d12\u002d06T20:31:18+00:00","65da32de5c3a663d8eb38c8b659844dda8a26b99ce0d5c174342e8fe358c6d90":"2026\u002d12\u002d05T20:31:11+00:00","68a05e7331b104ef0d604791265d96dedd64e3d70ad29deca5c49136453ef7ee":"2026\u002d12\u002d05T20:31:11+00:00","6975db1c49352d360a3017217bc449e710f7f32e1a7fb35325ae18c2961b0b5d":"2026\u002d12\u002d07T20:31:26+00:00","6aaf0524354d4e148d4ea3000468d6caf593bc5de20725029e571332b5d3f7cc":"2026\u002d12\u002d05T20:31:11+00:00","6b4af53c5688d0cc748e885daa8361500de263b1d2e22dd1fd0b5f6691cd89f5":"2026\u002d12\u002d04T20:31:17+00:00","6c348585e5452233fdc81ae4c8e2d256085ca7def925982c057e4112b9ece040":"2026\u002d12\u002d07T20:31:26+00:00","6c8ed0d7b1253fc383dd3a86a6738f8284add44f10a83730d1c52a93141e6521":"2026\u002d12\u002d04T20:31:17+00:00","733f1c2721d0d4ae114a9d86a75fc34aba47ea98e0a2c5b6c3c369de5947a95b":"2026\u002d12\u002d05T20:31:11+00:00","738111ebc8c098c67d3480294a075c26b44a9d8f793cae194ab97776d7f11585":"2026\u002d12\u002d09T20:31:17+00:00","75b5c7e3b415fdbf72d88767c45dec1294f5bbd0346c44d2a58a7c02e48a4c47":"2026\u002d12\u002d06T20:31:18+00:00","7946528c84187b22b57cbef5848a16b4830b7adfc726381c355ccfee4165c046":"2026\u002d12\u002d09T20:31:17+00:00","79dae06fe17d0cacadd2a47d650cd07be83b276bf269034c2c797877f1b4f845":"2026\u002d12\u002d04T20:31:17+00:00","7a806a3265d1ab8c698be28a6b2e8b3f056494b210a4fb967fb254ce89173c47":"2026\u002d12\u002d08T20:31:23+00:00","7bd00c7aa5349345552f7876063195e29ab1f52eedd00866b5960a94eaa9bf16":"2026\u002d12\u002d07T20:31:26+00:00","7f5563533512713feb591eab8df701b9ff661872f75881b3daaf58f00b851b05":"2026\u002d12\u002d06T20:31:18+00:00","8189c0b90e0159e5c5302d0a808dac966060370a2a10dafd83d4054cea027243":"2026\u002d12\u002d08T20:31:23+00:00","8208cbcc2e7418594b647d7884e408b6c3c438db94db790d1f210389efc6fb41":"2026\u002d12\u002d06T20:31:18+00:00","83fd3c2bb1c4eb482f73144d956cf4ea43e3aa7ce49d62370a7a67202e24a5e1":"2026\u002d12\u002d09T20:31:17+00:00","84418a7340c827b09923dcd54e7d6f819cea4cea6743e1a235fe55813035dca6":"2026\u002d12\u002d09T20:31:17+00:00","865dae273d3328edf6a91de654027afc74f3fbda9954c505b062bd8907e6b50f":"2026\u002d12\u002d04T20:31:17+00:00","87021526d24936a3f43ced02f68bb06559260eeb939cb8995294aa704fa86061":"2026\u002d12\u002d06T20:31:18+00:00","8799b1f76cc2005542a463d13598217b404cbb0ab6f6deec233af22630e02781":"2026\u002d12\u002d09T20:31:17+00:00","87b44f4c72ce6818ad3f6403a5ba1f5e78d4eb8becb2f3dd8b5b6eea7f8e8c2e":"2026\u002d12\u002d05T20:31:11+00:00","8ccd2bc2cb5a5b892a2cbcaed7047d350016f4631fa218dacd59f44bd911f645":"2026\u002d12\u002d05T20:31:11+00:00","8e059d764e43580c8fa11d380c092c14576ee6595c960aee996388984bafb178":"2026\u002d12\u002d09T20:31:17+00:00","8f7f77581b16f5396c395deb5af807411bc651e373a51e1b04da607b8ccb623e":"2026\u002d12\u002d09T20:31:17+00:00","931d73a1707e53dbd894b7b63e4774e49ec62c144de10b648f1f416449dba512":"2026\u002d12\u002d04T20:31:17+00:00","99d266b386548259208d9c0e6f83ba48893b9b79bc10913b8d92743a74287cf9":"2026\u002d12\u002d07T20:31:26+00:00","9d572df658b6fd53ff706b281cd88aa970bc3b98ba02499a36e78a3b3d175fa1":"2026\u002d12\u002d08T20:31:23+00:00","9e16377137c9d82b9d37010fc595208ad6c5b8541b494d4ac7cca581937cf6fc":"2026\u002d12\u002d06T20:31:18+00:00","a235107a97b7fdc46b81e38f0f60921aa78ce2fdefb6605a3089dcd7c94f68b4":"2026\u002d12\u002d09T20:31:17+00:00","a4bb29b6083e706fc463c9a4e2a0830a095864fbb56bda65a76d87156227c4db":"2026\u002d12\u002d09T20:31:17+00:00","a5bf6bb7809d1d027b71ad9988dc18dc15afba362c01951e3a0d1ff420831f9e":"2026\u002d12\u002d07T20:31:26+00:00","a6f61dcfd2d3825b627159302e139aafd187c2a707343eadad98398d63102843":"2026\u002d12\u002d08T20:31:23+00:00","a745f65275a8965d849f42065de90b06ca68b1da020b3e7077a381d4c815c95e":"2026\u002d12\u002d09T20:31:17+00:00","ab775d9265d15c4fd9c39a08a54f7f15e1c47201f5ad0a769cc0b11a4f332d60":"2026\u002d12\u002d05T20:31:11+00:00","ac812d0358c17160b4f71f960aef461c6b6441bf0e10f330ea2446ff585a54a7":"2026\u002d12\u002d07T20:31:26+00:00","ad9da5a17167996377630eb8be43c238c5bc6dc9bb7bdee1fb83846b390ce02d":"2026\u002d12\u002d04T20:31:17+00:00","b38a5f4b1cfc9fa438b3b5f2ff28531fe12a143ad5d5bad0c6a5799992d5767a":"2026\u002d12\u002d09T20:31:17+00:00","b3e01d7e292be829d0fa439b68a0288d51076d2f20f9ab24365a0b8a66bdd595":"2026\u002d12\u002d06T20:31:18+00:00","b48a4348cb151d8d82e84f3e5d80890d8eab0bdac0da7574c9159b2d83bce348":"2026\u002d12\u002d04T20:31:17+00:00","b613fd6213a94d2ecedaf95aa19a3eedf63c1479200b91d99a3b3c160bf418dd":"2026\u002d12\u002d06T20:31:18+00:00","b987537a4473c7fd6f1893899272a9a0e573f11fb5d2090d8edf86c790c2eedc":"2026\u002d12\u002d04T20:31:17+00:00","ba6f6b7db7ae286937ab7c4189ff9399768796d19c5ebede43188be254dd88e7":"2026\u002d12\u002d06T20:31:18+00:00","baa0797de87ff11314b5bdb613c4e51eeb38c3a7d0f6437f3a34e1fa81832d99":"2026\u002d12\u002d09T20:31:17+00:00","bad61ce862d2fdb409715dfd525df9c9b384cb87dfd2b2414a1e0d6fb26269ef":"2026\u002d12\u002d09T20:31:17+00:00","bdba5550343180f51c45c9f061973ebd1566d8960b71b3d19d59b6904db1fe2b":"2026\u002d12\u002d07T20:31:26+00:00","bed859de031018d0ac1a39a44c10dde45ad032523a39e4f398e4d87a489435c9":"2026\u002d12\u002d07T20:31:26+00:00","c0248ee43daebb203ee736656eb4437df93d2db38574814bb025ef9b3b7bd3fa":"2026\u002d12\u002d08T20:31:23+00:00","c245c5b789db765a378ccf2a484660fd7fc563549b70d5faa11d29aaa115694f":"2026\u002d12\u002d07T20:31:26+00:00","c93467c2b98f5c54300774fc4ae54d28cd435fb4acac96e4edef489b5e3e4c81":"2026\u002d12\u002d04T20:31:17+00:00","c95746ab21ae025afc81640d199019c7ceaf60949ac991d8a8e54e96cf3e5ade":"2026\u002d12\u002d04T20:31:17+00:00","cc3eff7f859bfee4709b7e891790222c6ebbac8715c8effc09865e74981120fa":"2026\u002d12\u002d08T20:31:23+00:00","cf68b859bb80b36f40c5afb1fe20d29a8c2df9850891e644e22700852c2b811d":"2026\u002d12\u002d05T20:31:11+00:00","d0361ab7fe203c06d9947fcdb2cc20b00a0debf4b1b8c49d24d957547014c9c7":"2026\u002d12\u002d09T20:31:17+00:00","d29da5eb20de56b6a937fcf688d6da369d14c85380c5f7e7178a53293e564e35":"2026\u002d12\u002d06T20:31:18+00:00","d45d2feaba5e51f340277508c88dd3cb9e0eae9a12062bb2415b11bfb94d3555":"2026\u002d12\u002d05T20:31:11+00:00","d4f61875a7a83a32f0ed2b9984c658ef7c46042c8f24ba7099aafd2d167c3868":"2026\u002d12\u002d08T20:31:23+00:00","d75c49effcd259eed0e03b7135a39471642b39b5d3711732902571d80e7d95ea":"2026\u002d12\u002d06T20:31:18+00:00","d77a372367cb29701da278f07348394e7c1d2b34f56347d60803b7f1404528bd":"2026\u002d12\u002d07T20:31:26+00:00","d92f0def160bdc1927d17f03610f8683899a12055531db8e6dc62dbc9840c680":"2026\u002d12\u002d06T20:31:18+00:00","da480422c2ada585563988a08b77c67bce67bf3800c126364c4d80fd86fad23f":"2026\u002d12\u002d08T20:31:23+00:00","dce0dbd1148cc3a5bbd1b7449838bc670ea7621edc2f628e6d75ee80744a2f92":"2026\u002d12\u002d08T20:31:23+00:00","ea61f2e9d76a31cf711449fb1aea8fb7146ce69c6fe48ed705d81a74f9b17340":"2026\u002d12\u002d06T20:31:18+00:00","ebb324bc960d53b4ffbf5ce163457cb79bdc9b0073920f0d5dc56dc744efde28":"2026\u002d12\u002d04T20:31:17+00:00","ec2c6e2d9de4990b7a68013edad27ac326366e116f38178659e6ac6e00cce396":"2026\u002d12\u002d06T20:31:18+00:00","ec98185a443f0480bf02553686be0b54b08bf86e4f993a1dc8e967224ba12b73":"2026\u002d12\u002d08T20:31:23+00:00","ef50a659157d5cbc01b077b81a249e9f813bf808fc733cebe85812d91b7912ca":"2026\u002d12\u002d05T20:31:11+00:00","ef67798530cae6b2927c8cab486e84a5269a1258a704455acad9ea48e5c9029d":"2026\u002d12\u002d06T20:31:18+00:00","f05cb009e3f94f3a218b407c1f6a462baa94b81721c06f6bb7398fc0c6f66e2f":"2026\u002d12\u002d05T20:31:11+00:00","f4e4546a625a3c5b18e7f4619d6f2e1d4326bd0a0786a2313f05b2c6a6540863":"2026\u002d12\u002d07T20:31:26+00:00","f9b5d7c7630a49d581e8273d754de6e7926d9cf8dc3ffdbef528c3e3cb7691c4":"2026\u002d12\u002d06T20:31:18+00:00","fb598781b5d70f110d7109ff0589f7b1bf5c37188943cb6190a5a9a4ecf2b68d":"2026\u002d12\u002d08T20:31:23+00:00","fc9a902f53cf15fa64f92105463894c550c51abe782c6320589e794611fb9f9a":"2026\u002d12\u002d08T20:31:23+00:00","fcd8d5e7199a584aed19b04f1143bef86422143b911cbbbfa2de75c61c51657e":"2026\u002d12\u002d09T20:31:17+00:00"},"retry_floors":{"RSS/LWN.net":"2026\u002d12\u002d02T20:31:17+00:00","Reddit":"2026\u002d12\u002d02T20:31:17+00:00"},"source_windows":{"GitHub":{"next_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","retry_floor":"none","since":"2026\u002d12\u002d08T20:21:23+00:00","status":"empty","until":"2026\u002d12\u002d09T20:31:17+00:00"},"Hacker News":{"next_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","retry_floor":"none","since":"2026\u002d12\u002d08T20:21:23+00:00","status":"success","until":"2026\u002d12\u002d09T20:31:17+00:00"},"RSS/GitHub Trending \u002d Daily":{"next_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","retry_floor":"none","since":"2026\u002d12\u002d08T20:21:23+00:00","status":"empty","until":"2026\u002d12\u002d09T20:31:17+00:00"},"RSS/LWN.net":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d09T20:31:17+00:00"},"RSS/Simon Willison":{"next_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","retry_floor":"none","since":"2026\u002d12\u002d08T20:21:23+00:00","status":"success","until":"2026\u002d12\u002d09T20:31:17+00:00"},"Reddit":{"next_cutoff":"none","previous_cutoff":"bootstrap","retry_floor":"2026\u002d12\u002d02T20:31:17+00:00","since":"2026\u002d12\u002d02T20:31:17+00:00","status":"failure","until":"2026\u002d12\u002d09T20:31:17+00:00"},"Telegram":{"next_cutoff":"2026\u002d12\u002d09T20:31:17+00:00","previous_cutoff":"2026\u002d12\u002d08T20:31:23+00:00","retry_floor":"none","since":"2026\u002d12\u002d08T20:21:23+00:00","status":"success","until":"2026\u002d12\u002d09T20:31:17+00:00"}},"until":"2026\u002d12\u002d09T20:31:17+00:00"} -->
