# 03｜Gemini 作圖空間全解析與 6 大實拍爆改實戰（含空間改造與高張力穿插海報）

> 許多人只把 Gemini 當成純文字對話框，卻忽略了它內建的**全螢幕沉浸式作圖空間**與**物件卡片互動編輯器**。本章將 Adrian Punk 原文後半段最精華的 6 大實拍圖玩法拆解成「**可複製提示詞 ＋ 設計總監原理拆解 ＋ Google Flow 真實 Before / After 實跑對比**」，明天上課就能直接帶學生做！

---

## 一、Gemini「作圖空間」介面導覽（零門檻抄作業入口）

1. 在 Gemini 網頁端或桌面端輸入框左下角，點擊 **`＋`（上傳與工具）** → 勾選 **「製作圖片」**。
2. 畫面立刻切換為全螢幕沉浸式作圖空間，頂部分為 **6 大主題頻道**：
   - **`精選`（Featured）：** 官方精選視覺風格範本。
   - **`調整風格`（Adjust Style）：** 如 `@bluehour` 藍調時刻、復古夢核、膠片感一鍵重打光。
   - **`設計`（Design）：** 高張力商業海報、瑞士網格排版、貼紙模板。
   - **`視覺化`（Visualize）：** `Greenhouse` 溫室空間、室內軟裝、建築空間原地重塑。
   - **`創作者`（Creators）：** 明星與設計師聯名人像、時尚 Lookbook 重拍。
   - **`生成視頻`（Video）：** 串聯動態影片生成。
3. **填空式 `@風格` 工作流：** 點選任一範例卡片，輸入框會自動生成填空模板，上傳手機實拍原圖即可改出商業級成品。

---

## 二、6 大實拍爆改實戰（全部經 Google Flow 實跑驗證）

### 玩法 1：陰天旅遊廢片一鍵救成「藍調時刻大片」（`@bluehour`）

- **適用痛點：** 旅遊遇到陰天灰濛濛、天空毫無層次，但纜車／山景／海灣構圖本身很好。
- **操作方式：** 上傳陰天原圖 → 在「調整風格」選 `@bluehour`（或在 Flow 提示鎖定地景不動、僅重塑暮光天空與城市燈火）。
- **實戰可用指令：**
```text
Transform the lighting and atmosphere of this exact photo into a cinematic Blue Hour twilight: keep the exact cable car tracks, hillside trees, bay shoreline, and distant city buildings 100% locked in position, replace the gloomy overcast sky with a deep cobalt-indigo twilight sky with a warm magenta-amber horizon glow, and turn on warm golden city lights and soft cable-track lamp glows. Natural high-end photography, zero text.
```

| Before：陰天灰濛纜車海灣隨手拍 | After：Google Flow 實跑藍調時刻救援 |
| :---: | :---: |
| <img src="../images/play01_cloudy_bay_before.jpg" width="320" alt="陰天原圖"> | <img src="../images/play01_bluehour_after.jpg" width="320" alt="藍調時刻成圖"> |

> **設計觀察：** 纜車軌道、兩側山林與遠處海灣天際線 **100% 原地鎖死**，只將陰沉天空轉成鈷藍漸層紫紅晚霞，同時自動點亮城市暖黃燈火與軌道燈。

---

### 玩法 2：實景店面原地爆改「陽光溫室花園空間」（`Greenhouse` 空間玩法）

- **適用痛點：** 探店靈感、毛坯房／老店翻新提案、室內設計想快速預覽「如果整間店改成玻璃溫室會長怎樣？」
- **操作方式：** 上傳原店內實拍圖 → 在「視覺化」套用 `Greenhouse`（或鎖定現有動線與桌椅透視進行空間材質重塑）。
- **實戰可用指令：**
```text
Spatial interior redesign into a sunlit botanical Greenhouse conservatory: keep the exact camera angle, seating layout, floor perspective, and round wood table from this cafe photo, transform the ceiling and walls into a lush glasshouse conservatory with black steel-framed glass skylights, hanging ferns, lush monstera and tropical indoor plants overflowing softly around the concrete and wood space, warm dappled sunlight streaming through glass. Zero text.
```

| Before：極簡水泥日式咖啡館實拍 | After：Google Flow 實跑溫室花園空間爆改 |
| :---: | :---: |
| <img src="../images/play02_cafe_before.jpg" width="320" alt="原咖啡館實拍"> | <img src="../images/play02_greenhouse_after.jpg" width="320" alt="溫室空間改造"> |

> **空間鎖定檢核：** 原本的吊掛白紙燈籠、右側深藍卡座沙發、小圓木桌與桌上的粉紅特調飲品全都留在原透視座標上，只有牆面與天花板原地生長成黑色鋼構玻璃天窗與熱帶蕨類／龜背芋溫室。

---

### 玩法 3：斜拍雜亂桌面一鍵切換「商業高角度俯拍機位」

- **適用痛點：** 在咖啡廳低角度斜拍時，背景常拍到隔壁桌客人的椅子、牆上插座或雜亂走道。
- **設計原理：** 要求模型當「虛擬攝影師重新架設腳架」，保留桌面上所有器皿、飲品與卡片的相對關係，將相機視角（Camera Angle）重算至 **80°–90° 高角度商業俯拍**並替換成乾淨胡桃木桌面。
- **實戰可用指令：**
```text
One-click camera angle change: keep the exact 3 coffee glasses (white porcelain cup, whiskey ice-ball glass, tall tulip cold-brew glass), dark wooden tray, and two small tasting cards identical, and shift the camera viewpoint to a clean, high-craft high-angle 80-degree commercial overhead tabletop shot against a clean dark matte walnut cafe tabletop, removing all cluttered background chairs and wall outlets. Zero text.
```

| Before：雜亂低角度斜拍（「1豆3喝」手沖） | After：Google Flow 一鍵切 80° 商業俯拍機位 |
| :---: | :---: |
| <img src="../images/play03_angled_coffee_before.jpg" width="320" alt="低角度斜拍"> | <img src="../images/play03_overhead_after.jpg" width="320" alt="商業俯拍機位"> |

> **觀察重點：** 雜亂的椅背與牆角全部消失，三款器皿（白瓷杯＋湯匙、威士忌冰球杯、高腳鬱金香冷萃杯）與兩張白色品鑑卡的材質、咖啡液色澤與木托盤紋理完全延續，視角精準抬高成商攝影棚俯拍構圖。

---

### 玩法 4：隨手拍爆改「高張力瑞士網格 ＋ 巨字前後景 3D 穿插」商業海報

> [!IMPORTANT]
> **為什麼這張海報看起來像美術館國際展海報，而不是普通「照片上壓字」？**  
> 關鍵在於 **3 大平面設計法則**：
> 1. **巨字前後景空間穿插（3D Depth Interleaving）：** 巨型無襯線白字 **`PENANG / 26`** 不是貼在圖層最上方，而是**鑽到前景羅馬柱、藤編吊燈與棕櫚葉後面，同時壓在後方深色門面之前**，把平面排版拉出三層空間景深！
> 2. **瑞士國際主義網格（Swiss Architectural Grid）：** 左上角以極高反差的亮朱紅橙 **`#FF3B1D`** 壓出極細網格線與緊湊的繁體中文展訊「南洋視覺實驗展 · 檳城限定」。
> 3. **工程座標補齊細節：** 底部極細邊框帶出經緯度數據（`5.4141° N, 100.3288° E · GEORGE TOWN`），讓旅遊街拍瞬間升級為當代策展海報。

- **實戰可用指令（請務必同時描述「哪些前景物件要遮住文字、哪些背景要在文字後方」）：**
```text
Transform this exact Penang shophouse street photo into a high-tension international museum Swiss-grid art exhibition poster (3:4 vertical): place gigantic bold white condensed sans-serif typography reading "PENANG / 26" across the upper-middle frame so the giant letters physically weave BEHIND the foreground Roman colonnade pillars, rattan pendant lamps, and tropical palm leaves while sitting IN FRONT of the recessed cafe wall to create dramatic 3D foreground/background depth interleaving; add ultra-thin vermilion-orange #FF3B1D Swiss architectural grid lines in the upper-left corner with crisp Traditional Chinese exhibition copy "南洋視覺實驗展 · 檳城限定" and fine engineering coordinate metadata "5.4141° N, 100.3288° E · GEORGE TOWN" along the bottom grid. Strictly Traditional Chinese, zero typos, zero Simplified Chinese.
```

| Before：南洋騎樓咖啡館街邊隨手拍 | After：Google Flow 實跑瑞士網格巨字穿插海報 |
| :---: | :---: |
| <img src="../images/play06_arcade_before.jpg" width="320" alt="騎樓街景原圖"> | <img src="../images/play06_swiss_poster_after.jpg" width="320" alt="瑞士網格前後景穿插海報"> |

---

### 玩法 5：咖啡館生活抓拍一鍵重拍成「一線先鋒時尚 Lookbook 大片」

- **頻道位置：** Gemini 作圖空間「`創作者`（Creators）」
- **核心價值：** 只要一張普通生活抓拍，就能把**本人真實五官、髮型、窄框墨鏡（甚至鏡腿上的小銀飾）與項鍊吊墜** 100% 鎖死，同時重塑站姿、訂製炭黑廓形西裝與美術館拉絲不鏽鋼＋磨砂玻璃空間光影！
- **實戰可用指令：**
```text
Editorial high-fashion Lookbook portrait reshoot: strictly lock this exact person's facial features, short black hair, narrow black sunglasses (including tiny silver temple detail), and silver pendant necklace; transition him into a poised three-quarter standing pose wearing a tailored charcoal-black oversized architectural blazer inside a minimalist contemporary art museum with brushed stainless steel walls and fluted frosted glass, dramatic diagonal geometric natural sunlight slicing across his nose bridge and jawline. Magazine campaign quality, zero text.
```

| Before：戶外咖啡座抓拍原圖 | After：Google Flow 實跑美術館先鋒時尚 Lookbook |
| :---: | :---: |
| <img src="../images/play07_casual_portrait_before.jpg" width="360" alt="生活抓拍原圖"> | <img src="../images/play07_lookbook_after.jpg" width="360" alt="美術館時尚 Lookbook"> |

---

### 玩法 6：互動式編輯器 — 「先轉風格，再用選擇卡片精準 HEX 改色」

在 Gemini 編輯區不需要反覆寫幾百字的「請改左邊那位人物的包包但不要改後面氣球」：

1. **轉整體氛圍：** 先點 **`調整風格`**（例如轉為復古夢核風）與 **`改格式`**。
2. **啟動視覺物件點選：** 點擊 **`選擇（Select）`**，系統會自動辨識畫面裡的獨立主體與道具，並打上**白色識別圓點**（也可手動點擊畫面任意位置補點）。
3. **左側物件卡片逐項 HEX 調色：** 左側編輯面板會把每個物件拆成獨立卡片（如：`模特`、`機械手臂`、`手提包`、`平台高跟長靴`、`漂浮紅色毛絨幾何體`），每張卡片旁皆附當前主色點。選中卡片直接輸入精確 **HEX 色號**改色，**背景石柱與其餘道具一像素都不會跟著飄移**！
