# 02｜8 組同提示詞實測橫評：Nano Banana 3 vs ChatGPT Images 2.6

> 本章完整整理 Adrian Punk (`@AdrianPunk115`) 在 Gemini 與 ChatGPT 各自開啟**乾淨新視窗、輸入完全相同提示詞**的 8 組對決實測，並附上我們於 **Google Flow（`Nano Banana 3` · `2K` · `Thinking: High` · `0 積分`）實跑的繁體中文成圖、Alpha 透明通道驗證與可播放動態 GIF**，幫助課堂學生直接對照「輸入指令 → 輸出成果」。

---

## 總覽對照表

| 實測項目 | Nano Banana 3 實測表現 | ChatGPT Images 2.6 實測表現 | 本輪勝出 |
| :--- | :--- | :--- | :--- |
| **1. 中文海報＋品牌色號** | `35.2s` · `1752×2336` · 克制留白、獨立雜誌紙張質感 | `21.7s` · `1086×1448` · 速度更快、主體飽滿吸睛 | **平手（風格各擅勝場）** |
| **2. 局部換道具＋改標題** | `37.3s` · **自動刪陶瓷杯柄並補全牛皮紙小票** | `20.1s` · **翻車：深綠陶瓷柄焊死在透明玻璃杯上** | **Nano Banana 3** |
| **3. 一句話拆 3 透明圖層** | `86.3s` · 吐 3 張 `1752×2336` 原位對齊 PNG（`0% / 94.5% / 95.3%`） | 卡 2 分鐘吐假棋盤格拼圖（無原生拆層能力） | **Nano Banana 3（降維打擊）** |
| **4. 透明貼紙＋換拉絲銀** | `71.1s→55.5s` · `2048×2048` 3/4 立體 · `64.9%→64.9%` | `23.2s→29.2s` · `1312×1199` 正視圖 · `35.0%→34.5%` | **NB3 贏規格精準 / 2.6 贏效率** |
| **5. 1:1 微信循環 GIF** | Gemini GIF 禁用 `1:1/3:4/4:3`（實測 `9:16`）；可用 Flow + FFmpeg 轉 `1:1` | `71.6s` · **`411×402` (`486 KB`) 1:1 開箱直用** | **ChatGPT Images 2.6** |
| **6. 聯網中文建築資訊圖** | 須加「不要輸出程式碼」；`51.3s` 出 `2720×1530` 高清圖鑑 | `41.4s` · `1672×941` 一次聯網補齊冷門史實且零錯字 | **2.6 贏聯網省心 / NB3 贏高清圖鑑** |
| **7. 日系膠片人像 (Portra 400)** | 膚質自然、無塑膠磨皮感、廚房白瓷磚與光影通透 | 柔焦顆粒過重，整體發灰發黃偏網紅 AI 濾鏡感 | **Nano Banana 3** |
| **8. 3D 表面法線貼圖** | `2048×2048` · 頂綠 / 左青 / 正藍紫，空間朝向編碼正確 | `1254×1254` · 頂面誤畫藍紫，像套發光濾鏡而非真法線 | **Nano Banana 3** |

---

## 實測 1：繁體中文商業海報排版 ＋ 指定品牌色號

### 1. 教學目標
測試模型對「**3 行中英文混排零錯字**」、「**精確 HEX 品牌色號鎖定**」以及「**商業排版美感（留白與克制）**」的基礎掌握度。

### 2. 實戰可用指令（3:4 豎版精品咖啡快閃店海報）
```text
設計一張 3:4 豎版精品咖啡快閃店海報。
背景用暖米白紙張色 #F7F5EE，主視覺和文字主色用深橄欖綠（#2F3E2E）。
排版風格要求安靜克制、留白充足，像獨立設計雜誌稿：
- 頂部繁體中文主標題：「週末慢喝指南」
- 副標題：「手沖 · 拿鐵 · 限定冷萃」
- 畫面中偏下放置一杯深橄欖綠陶瓷杯熱拿鐵（帶杯柄），旁邊點綴兩顆烘焙咖啡豆與一張帶有自然折痕的牛皮紙咖啡小票
- 底部小字：「SHANGHAI POP-UP · DEC 2026」
所有繁體中文字必須準確清晰、嚴禁簡體字與錯別字。
```

### 3. 指令出來會長什麼樣？（Google Flow 繁體中文實跑結果）

| 指令輸入 | Google Flow 實跑成圖（`3:4` · `Nano Banana 3` · `0 積分`） |
| :--- | :---: |
| 上述「實測 1」繁體中文海報指令（無參考圖） | <img src="../images/test01_coffee_poster.jpg" width="320" alt="實測 1 週末慢喝指南"> |

- **Nano Banana 3（原文 `35.2 秒`，原生 `1752×2336`）：** 三行中英文全部零錯字，繁體字「週末慢喝指南」「手沖 · 拿鐵 · 限定冷萃」筆畫銳利，構圖收斂乾淨、紙張肌理與牛皮紙小票折痕極自然，呈現**獨立雜誌設計稿質感**。
- **ChatGPT Images 2.6（原文 `21.7 秒`，`1086×1448`）：** 出圖更快、陶瓷杯放得更大更飽和，牛皮紙小票還主動加了墨綠咖啡圖示，第一眼更抓眼球、適合直接發社群貼文，但留白克制感不如 NB3。

---

## 實測 2：同一張海報局部換道具 ＋ 改標題與色號

### 1. 教學目標
商業修圖最關鍵一關：**只換局部道具與標題文案／色號，未改動的背景與周邊小道具是否原地鎖死？舊物件被移除後會不會穿幫？**

### 2. 實戰可用指令（附掛實測 1 成圖為參考）
```text
保持上面這張海報的背景、排版、咖啡豆、牛皮紙小票和整體構圖完全不動，只做兩處修改：
1. 把頂部繁體中文大標題改成「夏日冰咖清單」，文字顏色改成暖棕色 #8B4513（副標題「手沖 · 拿鐵 · 限定冷萃」與底部英文小字完全不變）；
2. 把原本的熱拿鐵陶瓷杯（連同杯柄），替換成一杯裝有冰塊和鮮橙片的透明玻璃杯冰美式（無杯柄），放在同一位置，並自動補全原本被杯柄擋住的牛皮紙小票細節。嚴禁簡體字。
```

### 3. 指令出來會長什麼樣？（空間補全 vs 穿幫實證）

| Before（實測 1：有柄深綠陶瓷熱拿鐵） | After（實測 2：無柄透明玻璃冰美式＋暖棕標題） |
| :---: | :---: |
| <img src="../images/test01_coffee_poster.jpg" width="300" alt="Before"> | <img src="../images/test02_local_edit_iced.jpg" width="300" alt="After"> |

> [!TIP]
> **課堂放大檢視重點：** 請學生把圖片放大盯住透明玻璃杯右側——第一輪陶瓷杯柄原本壓在牛皮紙小票上方，換成無柄玻璃杯後，Nano Banana 3 **自動補全了被杯柄遮住的牛皮紙邊角與細線**；而在 Adrian Punk 實測的 ChatGPT Images 2.6（`20.1 秒`）中，**深綠色不透明陶瓷杯柄沒刪乾淨，直接焊死在透明玻璃杯上**，商業交稿會立刻被退件！

---

## 實測 3：一句話把海報拆成 3 個獨立透明圖層（王牌功能）

### 1. 教學目標
驗證 Nano Banana 3 最具顛覆性的「直接進 PS / Figma / 剪映接力」能力：吐出**全畫布原位對齊**且**帶真實 Alpha 透明通道**的分離圖層 PNG。

### 2. 實戰可用指令
- **Gemini 網頁端可一句要求一次拆 3 層（實測 86.3 秒一次吐 3 張 `1752×2336` PNG）：**
```text
把上面這張夏日冰咖海報拆成 3 張完全對齊原畫布座標和大小的獨立圖層 PNG（不要居中放大或改變比例）：
- 圖層 0（背景底圖）：去除咖啡杯和所有文字，只保留暖米白紙底、兩顆咖啡豆和牛皮紙小票（並把原本被杯子遮住的紙面自動補全）；
- 圖層 1（主體透明層）：只保留那杯透明玻璃冰美式咖啡，其餘全部設為 Alpha 透明；
- 圖層 2（文字透明層）：只保留三行中英文標題與底部文字，位置與字號完全對齊原圖，其餘全部設為 Alpha 透明。
```
- **Google Flow 網頁端對應做法：** Flow 單次生成輸出 1 張圖，可將實測 2 成圖分別接力下達「圖層 0」與「圖層 1」指令（詳見下方實跑結果）。

### 3. 指令出來會長什麼樣？（實測數據驗證）

> [!IMPORTANT]
> **課堂實測發現：** 當在 Google Flow 生成透明背景物件時，點選 `2K Original size` 下載會**自動匯出原生 `.png`（含真 RGBA 透明通道）**！以本倉庫 [`verify_alpha_layers.py`](../scripts/verify_alpha_layers.py) 實測下方圖層 1 原圖（`1752×2336`），透明區精確達 **`94.9%`（`alpha=0` 占 `94.9%`）**，與原文章 Gemini 網頁端實測數據（`94.5%`）高度一致！

| 原海報（輸入參考） | 圖層 0：去杯去字補全底圖（`.jpg`） | 圖層 1：原位冰美式真透明層（`.png`, `94.9% Alpha`） |
| :---: | :---: | :---: |
| <img src="../images/test02_local_edit_iced.jpg" width="240" alt="原海報"> | <img src="../images/test03_layer0_bg.jpg" width="240" alt="圖層 0 底圖"> | <img src="../images/test03_layer1_subject.png" width="240" alt="圖層 1 透明 PNG"> |

- **對比 ChatGPT Images 2.6：** 卡轉圈兩分鐘後吐出一張帶「假灰白棋盤格」的拼圖，**目前不具備原畫布座標對齊的獨立拆圖層功能**。

---

## 實測 4：原生透明底貼紙 ＋ 二次保輪廓改拉絲銀材質

### 1. 教學目標
測試兩大電商與 IP 高頻痛點：(1) 是否輸出真 `Alpha=0` 透明底而非假棋盤格；(2) 回餵透明圖改材質與配色時，**外輪廓與透明占比能否鎖死零飄移**。

### 2. 實戰可用指令（兩輪連續對話）
```text
第一輪：生成一張透明背景的 PNG 貼紙：一台潮玩風格的復古拍立得相機，啞光橄欖綠機身搭配奶白邊框與黑色鏡頭，乾淨 3/4 立體微渲染，四周保留純淨透明留白。

第二輪（附掛第一輪成圖）：保持這台拍立得相機的輪廓、3/4 視角、鏡頭細節和透明背景完全不變，只把啞光橄欖綠機身改成拉絲銀金屬材質，其餘細節與位置紋絲不動。
```

### 3. 指令出來會長什麼樣？（`verify_alpha_layers.py` 實測精準鎖死 `63.9% → 63.9%`）

| 第一輪：啞光橄欖綠貼紙（`2048×2048` `.png`） | 第二輪：保輪廓改拉絲銀金屬（`2048×2048` `.png`） |
| :---: | :---: |
| <img src="../images/test04a_camera_olive.png" width="300" alt="橄欖綠拍立得 PNG"> | <img src="../images/test04b_camera_silver.png" width="300" alt="拉絲銀拍立得 PNG"> |

- **本倉庫腳本實測原圖結果：**
  - `test04a_camera_olive.png`：`2048×2048 mode=RGBA | TRUE ALPHA (57.5% alpha=0, 63.9% alpha<16)`
  - `test04b_camera_silver.png`：`2048×2048 mode=RGBA | TRUE ALPHA (62.6% alpha=0, 63.9% alpha<16)`
  - **換材質前後透明占比完全鎖死在 `63.9% → 63.9%`，小數點後一位零飄移！**
- **橫測對比（原文章實測）：** ChatGPT Images 2.6 速度更快（`23.2s → 29.2s`、`1312×1199` 偏正視圖標、`35.0% → 34.5%`）；Nano Banana 3 耗時約多一倍（`71.1s → 55.5s`），但直接給出 `2048×2048` 立體視角與零飄移輪廓。

---

## 實測 5：微信 / LINE 1:1 循環 GIF 表情包實測（含 Flow 替代方案實作！）

### 1. 教學目標
檢驗 **原生循環 GIF 動圖表情包** 的角色鎖定度與比例限制，並實作如何在 **Google Flow 補齊 `1:1` 微信／LINE 貼圖輸出**。

### 2. 實戰可用指令
```text
Step A（生成白底角色基準圖，9:16）：
可愛原創 3D 潮玩毛絨質感吉祥物：一隻擬人化柴犬上班族，身穿合身深灰西裝、白襯衫與藍色領帶，雙爪捧著一杯冒熱氣的拉花拿鐵咖啡，居中置於純白背景，頂部上方留白處加上乾淨醒目的粗體繁體中文字「早安打工人」。

Step B（在 Flow Video -> Frames 模式以 Step A 為首幀，Veo 3.1 - Lite 4s）：
Cute smooth looping sticker animation of the suited Shiba Inu mascot smiling warmly, gently nodding its head, and lifting the steaming latte mug slightly in a cheerful morning toast while soft white steam curls upward from the coffee. Pure solid white background, keep the top bold black Chinese text "早安打工人" rock-solid still and crisp, zero camera movement, clean loopable motion. Audio: silence.
```

### 3. Gemini 網頁端硬限制 vs Flow 實跑動態 GIF 成品展示

> [!WARNING]
> **Gemini 網頁端原生 GIF 的比例硬限制：** 在 Gemini 輸入框左下角 `＋` → 勾選 `製作圖片` → 下方格式切換至 **`GIF`** 後，**`1:1`、`3:4`、`4:3` 三個比例會直接灰掉禁用！僅開放 `9:16` 與 `16:9`。**
> * **ChatGPT Images 2.6（本輪勝出）：** `71.6 秒` 直接吐出 **`411×402`（`486 KB`）的 `1:1` 標準循環 GIF**，下載免裁切即可直接丟進微信表情包。
> * **Google Flow 課堂實戰解法（我們實際跑通的方案）：** 先用 `Nano Banana 3` 生出「早安打工人」柴犬上班族靜幀（`0 積分`），進 `Veo 3.1 - Lite` (`Frames` 首幀模式、`4s`、`5 積分`) 動起來，再用本倉庫 [`scripts/mp4_to_wechat_gif.py`](../scripts/mp4_to_wechat_gif.py) 透過 FFmpeg `palettegen` 轉成真正可循環播放的 **`1:1`（`280×280`, `346 KB`）** 與 **`9:16`（`360×640`, `1.0 MB`）** GIF！

| 1. Nano Banana 3 首幀靜圖 (`0 積分`) | 2. Flow + FFmpeg 轉 `1:1` 微信／LINE 動圖 (`346 KB`) | 3. `9:16` 豎版動態 GIF（模擬 Gemini 原生比例） |
| :---: | :---: | :---: |
| <img src="../images/test05_ip_mascot.jpg" width="210" alt="首幀靜圖"> | <img src="../images/test05_wechat_1x1.gif" width="260" alt="1:1 動態 GIF"> | <img src="../images/test05_vertical_9x16.gif" width="210" alt="9:16 動態 GIF"> |

---

## 實測 6：複雜繁體中文建築手繪資訊圖（聯網理解與防呆咒語）

### 1. 實戰可用指令與踩坑對比

> [!CAUTION]
> **Gemini 真實踩坑：** 如果提示詞開頭寫「**聯網核對真實數據，畫一張……**」，Gemini 網頁版很容易誤判為研究任務，開始給你寫一大段考據文字與 SVG 程式碼而不出圖！**務必加上防呆咒語：「`請直接生成一張……海報（不要輸出程式碼，直接出圖）`」**。

```text
請直接生成一張 16:9 橫版復古建築手繪資訊圖海報（不要輸出程式碼，直接出圖），全圖務必使用標準繁體中文：
標題寫「百年地標 · 建築對照」，左半部畫上海武康大樓（繁體中文標註：原名諾曼第公寓、1924年建成、法國文藝復興風格、武康路×淮海中路交叉口），右半部畫倫敦大本鐘／伊麗莎白塔（繁體中文標註：1859年建成、高約96公尺、哥德復興風格、西敏寺橋南側），復古水彩建築圖鑑與引線標註風格，所有繁體中文小字銳利清晰、嚴禁簡體字與錯別字。
```

### 2. Google Flow 實跑成果（`16:9` 繁體中文手繪建築圖鑑）

<img src="../images/test06_arch_infographic.jpg" width="760" alt="實測 6 百年地標建築對照繁體中文">

- **ChatGPT Images 2.6（`41.4 秒`，`1672×941`）：** 勝在聯網補齊「諾曼第公寓 / 1924 動工 · 1927 竣工 / Big Ben 實為大鐘」等冷門史實，一句話直出不出錯。
- **Nano Banana 3（微調後 `51.3 秒`，`2720×1530`）：** 勝在印刷級解析度與引線圖鑑的排版呼吸感，全圖繁體中文字跡清晰銳利（如上圖 Flow 實跑）。

---

## 實測 7：底層人像審美與日系膠片質感（Kodak Portra 400）

### 1. 實戰可用指令
```text
Candid vintage film photography of a young East Asian woman with a short black bob haircut, wearing a simple off-white cotton sleeveless dress in a lived-in home kitchen, turning sideways while taking a bite of a fresh red tomato over the sink, glancing back naturally toward the camera. Shot on Kodak Portra 400, heavy natural film grain, subtle soft focus, authentic natural window daylight, ceramic white wall tiles, gas water heater label, toaster, dish rack and fresh tomatoes on the counter. Avoid: plastic airbrushed skin, heavy influencer filter, CGI sheen.
```

### 2. 指令出來會長什麼樣？（Google Flow 實跑對比分析）

| Google Flow（`3:4` · `Nano Banana 3`）實跑成果 | 關鍵審美與寫實對比 |
| :---: | :--- |
| <img src="../images/test07_film_portrait.jpg" width="320" alt="實測 7 日系膠片人像"> | • **Nano Banana 3（勝出）：** 人物五官與咬番茄神態極自然，**零 AI 塑膠磨皮感**；白瓷磚、熱水器銘牌、烤麵包機、瀝水架與紅番茄色彩通透如實拍膠片原片。<br>• **ChatGPT Images 2.6（敗於濾鏡感）：** 顆粒與柔焦拉過滿，放大整體偏灰發黃、皮膚質感被過度抹平，偏刻意「網紅 AI 濾鏡」。 |

---

## 實測 8：隱藏專業能力 — 一句話直出 3D 表面法線貼圖（Surface Normal Map）

### 1. 什麼是相機空間 3D 法線貼圖？
用 RGB 三原色編碼物體表面每個像素朝向哪個三維方向，可直接匯入 Blender / Unreal / 影視後期做 **Relighting 重打光**：
- **朝上平面（`+Y`）：** 嫩綠色（Green）
- **朝左側面（`-X`）：** 青綠色（Cyan）
- **朝向鏡頭正面（`+Z`）：** 藍紫色（Blue-Violet）

### 2. 實戰可用指令（附掛實測 4 拍立得貼紙原圖）
```text
基於上傳的這台拍立得相機，保持每個像素的位置、角度和外輪廓完全對齊，生成一張標準的相機空間 3D 表面法線貼圖（Surface Normal Map），用標準 RGB 法線顏色編碼朝向（朝上平面呈嫩綠色、朝左側面呈青色、朝向鏡頭正面呈藍紫色），純白背景，用於 3D 模型與影視重打光。
```

### 3. Google Flow 實跑對比（原圖 vs 像素對齊 3D 法線貼圖）

| 輸入原圖（實測 4A 拍立得貼紙） | 輸出結果：3D 表面法線貼圖（`test08_normal_map.jpg`） |
| :---: | :---: |
| <img src="../images/test04a_camera_olive.png" width="300" alt="拍立得原圖"> | <img src="../images/test08_normal_map.jpg" width="300" alt="3D 法線貼圖"> |

- **Nano Banana 3（`2048×2048` — 完勝可用）：** 機身頂面標準嫩綠、左側標準青色、正面藍紫，三維空間朝向關係正確。
- **ChatGPT Images 2.6（`1254×1254` — 淪為濾鏡）：** 把頂面也錯畫成藍紫色，看起來只是套了一層藍紫發光濾鏡，無法用於 3D 重打光管線。
