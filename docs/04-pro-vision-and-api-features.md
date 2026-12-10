# 04｜底層專業能力：實拍 HEX 改色、像素級實例分割與 3D 視覺管線

> 比起網頁端的風格濾鏡，Nano Banana 3 真正讓設計師、品牌視覺團隊與 3D／CV 開發者感到「Google 在掀桌子」的，是以下幾項直通專業設計與電腦視覺（Computer Vision）管線的底層能力——**全部皆已在 Google Flow 實跑驗證**。

---

## 一、實拍照片精確 HEX 控色 ＋ 自訂商用字體上傳

### 1. 實拍複雜光影下的物件級 HEX 精準替換
過去 AI 改色常讓整張照片偏色，或漏改了玻璃倒影裡的同款物件。現在你可以直接指定精確 **HEX 色號**，只改實拍照片裡的指定物件。

- **實戰可用指令（附掛咖啡館實拍圖）：**
```text
Exact HEX real-photo object recoloring: keep the entire cafe photo — large paper lantern, concrete floor sunlight patches, walls, wooden tables, and pink drink — 100% pixel-identical without moving a single detail; ONLY recolor the deep navy-blue fabric booth sofa on the right AND the matching second-row navy-blue sofa seen through the distant glass partition into exact vintage caramel orange #D95D2B, preserving natural fabric folds and sunlight highlights. Zero text.
```

| Before：原實拍（深藍色布藝卡座） | After：指定 `#D95D2B` 復古焦糖橙實跑對比 |
| :---: | :---: |
| <img src="../images/play02_cafe_before.jpg" width="320" alt="原深藍卡座"> | <img src="../images/play04_hex_recolor_after.jpg" width="320" alt="焦糖橙 HEX 改色"> |

> [!TIP]
> **關鍵物理一致性檢核：** 注意看遠處玻璃隔斷後方的**第二排沙發**以及卡座布面的**陽光高光折痕**——兩排沙發同步轉為焦糖橙 `#D95D2B`，而上方紙燈籠、水泥地陽光光斑與桌上的粉紅特調**一像素都沒有被波及**！

### 2. 上傳自訂商用字體檔
Gemini 與 Nano Banana 3 支援上傳品牌自訂字體檔，直接把海報畫面中的標題替換為品牌 VI 指定字體（不再受限於系統預設字型）。

---

## 二、可提示的稠密視覺感知（Promptable Dense Visual Perception）

過去這類工作必須依賴多個獨立專業 CV 模型（如 SAM 分割網路、Depth Anything 深度估計、法線預測網路）；現在全部整合進 Nano Banana 3，且直接用自然語言指揮！

### 1. 像素級實例分割（「1豆3喝」6 物體高精度遮罩實跑）

- **實戰可用指令（附掛玩法 3 俯拍咖啡圖）：**
```text
Pixel-level instance segmentation mask: keeping every single pixel, position, and outline strictly aligned to the uploaded overhead coffee photo, segment all 6 distinct objects into crisp flat solid neon-color masks over a clean dark background — bright cyan for the white porcelain cup, bright yellow for the whiskey ice-ball glass, bright magenta for the tall tulip glass (precisely tracing the thin stem and round base), grass green for the wooden tray (cleanly excluding the cups and cards), vivid blue for the left tasting card, and bright orange for the right tasting card. Zero text.
```

| 輸入參考：80° 商業俯拍原圖 | Google Flow 實跑：6 物體像素級實例分割遮罩 |
| :---: | :---: |
| <img src="../images/play03_overhead_after.jpg" width="320" alt="俯拍咖啡原圖"> | <img src="../images/play05_segmentation_mask.jpg" width="320" alt="6 物體像素級實例分割"> |

- **實測精準度：**
  - **亮青色：** 白瓷濃縮杯（含杯耳輪廓）
  - **亮黃色：** 威士忌冰球杯
  - **洋紅色：** 鬱金香高腳冷萃杯（**連細長杯腳與圓底座都精準貼合**）
  - **草綠色：** 木質托盤（**精準避開所有杯底與卡片區域**）
  - **亮藍／亮橙：** 兩張品鑑卡獨立成塊
- **適用場景：** 電商大量去背遮罩生成、視覺資產自動標註、局部區域保護編輯。

---

### 2. 度量深度估計（Metric Depth Estimation）
- 從單張二維實拍照片推算像素級距離（Z-depth 灰階或熱圖），可用於：
  - 3D 場景點雲／視差重建
  - 後期攝影機可調光圈景深虛化（Bokeh）
  - 確保文字與貼紙穿插時的正確前後遮擋判斷

---

### 3. 3D 表面法線貼圖（3D Surface Normal Map）

| 法線表面朝向 | 相機空間 RGB 色彩 | 專業用途 |
| :--- | :--- | :--- |
| 朝上平面 (`+Y`) | 嫩綠色 (`Green`) | 3D 模型材質與高低凹凸重現 |
| 朝左側面 (`-X`) | 青綠色 (`Cyan`) | 遊戲資產表面轉折資訊 |
| 朝向鏡頭正面 (`+Z`) | 藍紫色 (`Blue-Violet`) | 影視／廣告後期 **Relighting 重打光** |

| 輸入原圖（實測 4A 拍立得） | 輸出結果：3D 表面法線貼圖 |
| :---: | :---: |
| <img src="../images/test04a_camera_olive.png" width="280" alt="拍立得原圖"> | <img src="../images/test08_normal_map.jpg" width="280" alt="3D 法線貼圖"> |

---

## 三、API 端面向開發者與設計系統的新能力

| API 能力 | 規格／參考單價 | 適用工作流 |
| :--- | :--- | :--- |
| **原生矢量 SVG 輸出** | 直接輸出可縮放矢量路徑（`<path>`） | 極簡圖示、Logo 草案、扁平插畫；匯出後直接進 **Figma / Illustrator** 拉錨點編輯 |
| **原生 8K 超高解析度** | 單張 API 約 **`$0.34`** | 線下展板、機場／百貨燈箱、高像素電商主圖（建議先用 `1K–2K` 定稿再升 `8K`） |
| **多圖參考一致性** | 同時傳入多張參考圖 | 同時鎖定角色造型、產品包裝與空間光影，且單張固定定價不疊加圖片輸入 Token 費 |
| **跨端圖庫「庫（Library）」** | 網頁版與桌面端雲端同步 | 生成成圖與自訂 `@品牌風格` 自動集中於左側「庫」，隨時回翻接續修改 |
