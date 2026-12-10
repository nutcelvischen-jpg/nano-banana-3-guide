# Nano Banana 3 用法全指南（含 ChatGPT Images 2.6 横測 & 空間／海報／GIF 實戰教學庫）

> **從「平面 AI 抽卡」走向「直接進 Photoshop / Figma / 3D 管線接著幹活」的完整繁體中文教學指南。**  
> 本倉庫完整收錄 **8 組同提示詞橫測**、**Gemini 作圖空間 6 大實拍爆改（藍調時刻、溫室空間改造、高角度俯拍、瑞士網格巨字 3D 前後景穿插、時尚 Lookbook）**、**實拍 HEX 精準控色 & 6 物體實例分割**、**`1:1` 動態 GIF 貼圖工作流**、**`@品牌風格` 模板**，以及 **20 張經 Google Flow（`Nano Banana 3`）實跑驗證的對照圖與可播放動圖**。

[![Guide](https://img.shields.io/badge/教學文件-7_大章節-1C6BA0?style=flat-square)](docs/02-8-benchmarks-nb3-vs-gpt26.md)
[![Live Showcase](https://img.shields.io/badge/Flow_實跑成果-20_組實測圖與GIF-B82E22?style=flat-square)](#-google-flownano-banana-3課堂實跑成果牆)
[![Classroom Labs](https://img.shields.io/badge/課堂實驗-6_Hands--On_Labs-C47A3A?style=flat-square)](docs/06-decision-guide-and-teaching-lab.md)
[![Alpha QA Tool](https://img.shields.io/badge/檢核工具-verify__alpha__layers.py-2F3E2E?style=flat-square)](scripts/verify_alpha_layers.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-141414?style=flat-square)](LICENSE)

---

## 📚 原文引用（Citation）

本教學指南核心架構與實測架構整理自 **Adrian Punk (`@AdrianPunk115`)** 於 2026 年 12 月 10 日發布的原創長文評測，並由本倉庫補齊 Google Flow 繁體中文實跑對照圖、空間改造與 GIF 轉換腳本：

> **Adrian Punk (`@AdrianPunk115`). (2026, December 10).** *巨详细！Nano Banana 3用法全指南（含Image2.6 横测）* [X Article].  
> 原文連結：https://x.com/AdrianPunk115/status/2130996414348234799

詳細 APA / BibTeX 引用與同系列課程倉庫請見 [docs/citations.md](docs/citations.md)。

---

## 🖼️ Google Flow（Nano Banana 3）課堂實跑成果牆

> 以下展示圖片與動圖均於內建瀏覽器 **Google Flow（`Nano Banana 3` · `2K` · `Thinking: High` · `0 積分`；僅實測 5 動圖動畫片段使用 `Veo 3.1 - Lite 4s` 花費 `5 積分`）** 實際跑出。**全數圖文皆已切換為標準繁體中文**，學生可點擊上方各章查看完整「指令 → 成果」對照。

### A. 繁體中文商業海報、局部修圖、真透明拆層與 3D 法線

| 1. 繁體中文海報＋色號 | 2. 局部換冰美式＋自動補小票 | 3A. 圖層 0 自動補全底圖 | 3B. 圖層 1 真透明 PNG (`94.9%`) |
| :---: | :---: | :---: | :---: |
| <img src="images/test01_coffee_poster.jpg" width="190" alt="實測 1"> | <img src="images/test02_local_edit_iced.jpg" width="190" alt="實測 2"> | <img src="images/test03_layer0_bg.jpg" width="190" alt="圖層 0"> | <img src="images/test03_layer1_subject.png" width="190" alt="圖層 1"> |

| 4A. 原生透明貼紙 (`63.9% Alpha`) | 4B. 保輪廓改拉絲銀 (`63.9% Alpha`) | 5. 實戰 `1:1` 動態 GIF (`346 KB`) | 8. 3D 表面法線貼圖 |
| :---: | :---: | :---: | :---: |
| <img src="images/test04a_camera_olive.png" width="190" alt="實測 4A"> | <img src="images/test04b_camera_silver.png" width="190" alt="實測 4B"> | <img src="images/test05_wechat_1x1.gif" width="190" alt="實測 5 GIF"> | <img src="images/test08_normal_map.jpg" width="190" alt="實測 8 法線"> |

### B. 空間改造、高張力瑞士網格前後景穿插、實拍 HEX 改色、實例分割與 Lookbook

| 陰天轉藍調時刻 (`Before → After`) | 咖啡館爆改溫室花園 (`Greenhouse`) | 高張力瑞士網格＋巨字 3D 前後穿插 |
| :---: | :---: | :---: |
| <img src="images/play01_cloudy_bay_before.jpg" width="120"> → <img src="images/play01_bluehour_after.jpg" width="120"> | <img src="images/play02_cafe_before.jpg" width="120"> → <img src="images/play02_greenhouse_after.jpg" width="120"> | <img src="images/play06_arcade_before.jpg" width="120"> → <img src="images/play06_swiss_poster_after.jpg" width="120"> |

| 實拍 HEX 沙發改焦糖橙 `#D95D2B` | 低角度轉 80° 俯拍 → 6 物體實例分割 | 咖啡館抓拍 → 美術館先鋒 Lookbook |
| :---: | :---: | :---: |
| <img src="images/play02_cafe_before.jpg" width="120"> → <img src="images/play04_hex_recolor_after.jpg" width="120"> | <img src="images/play03_overhead_after.jpg" width="120"> → <img src="images/play05_segmentation_mask.jpg" width="120"> | <img src="images/play07_casual_portrait_before.jpg" width="130"> → <img src="images/play07_lookbook_after.jpg" width="130"> |

| 實測 6：16:9 繁體中文手繪建築資訊圖（防呆指令：`不要輸出程式碼，直接出圖`） |
| :---: |
| <img src="images/test06_arch_infographic.jpg" width="680" alt="實測 6 百年地標建築對照"> |

---

## 📖 章節目錄（繁體中文教學全集）

| 章節 | 內容重點 |
| :--- | :--- |
| **[01｜核心更新與 API 定價](docs/01-whats-new-and-pricing.md)** | 12/8 更新 5 大突破、為何叫板 Photoshop，以及 NB3 (`$0.0336–$0.0504`) vs GPT 2.6 Token 計價全對比 |
| **[02｜8 組同提示詞橫測詳解](docs/02-8-benchmarks-nb3-vs-gpt26.md)** | 含繁體中文實跑圖、可播放動態 GIF、完整指令、實測秒數／解析度／穿幫點與「禁程式碼」避坑咒語 |
| **[03｜Gemini 作圖空間 6 大玩法](docs/03-gemini-workspace-6-workflows.md)** | **`@bluehour` 救陰天、`Greenhouse` 爆改溫室、一鍵換俯拍、瑞士網格 3D 穿插海報、時尚 Lookbook、互動選擇卡片 HEX 改色** |
| **[04｜底層專業能力與 API](docs/04-pro-vision-and-api-features.md)** | **實拍 HEX 改色（連玻璃隔斷後沙發同步變色）、6 物體像素級實例分割、深度估計、3D 法線、原生 SVG 與 8K 超分** |
| **[05｜「創建品牌風格」實戰](docs/05-brand-style-workshop.md)** | 從單一墨鏡猴 Logo 延展成獨立茶飲品牌 `@punktea`：60–30–10 色彩規範＋工作台配置＋一句話三套商業物料 |
| **[06｜選型決策與 6 個課堂實驗](docs/06-decision-guide-and-teaching-lab.md)** | 11 維度總評表、退訂決策樹＋明天上課可直接帶做的 **6 個 Hands-On Labs** |
| **[07｜引用與延伸閱讀](docs/citations.md)** | 原文 APA / BibTeX 引用與同系列教學倉庫連結 |

---

## 🛠️ 課堂實用工具與模板（`scripts/` & `templates/`）

1. **品牌視覺準則 Markdown 模板：** [`templates/brand-style-guidelines-template.md`](templates/brand-style-guidelines-template.md)  
   直接改寫品牌名稱、5 色 HEX 與禁止項，上傳至 Gemini「庫 → 樣式 → 準則」即可建立專屬 `@brand`。
2. **Alpha 真透明與圖層對齊驗證腳本：** [`scripts/verify_alpha_layers.py`](scripts/verify_alpha_layers.py)  
   課堂現場檢查 AI 輸出的是「真 Alpha 透明通道 (`alpha=0`)」還是「實心假灰白棋盤格」，並一鍵生成棋盤格預覽圖：
   ```bash
   python scripts/verify_alpha_layers.py images/test03_layer0_bg.jpg images/test03_layer1_subject.png --preview qa_checkerboard.jpg
   ```
3. **Flow 動畫轉 `1:1` 微信／LINE 貼圖 GIF 腳本：** [`scripts/mp4_to_wechat_gif.py`](scripts/mp4_to_wechat_gif.py)  
   將 `Veo 3.1 - Lite` (`4s`) 產出的角色動圖影片，一鍵壓縮為 `< 500 KB` 的 `1:1`（`280×280`）與 `9:16`（`360×640`）循環 GIF：
   ```bash
   python scripts/mp4_to_wechat_gif.py mascot_anim.mp4 --out-1x1 images/test05_wechat_1x1.gif --out-9x16 images/test05_vertical_9x16.gif
   ```

---

## 🔗 同系列繁體中文 AI 教學倉庫

- **[nutcelvischen-jpg/flow-brand-tvc](https://github.com/nutcelvischen-jpg/flow-brand-tvc)** — `Gemini 4 Neon + Google Flow` 三層混合 50fps 品牌商業大片 Skill（附春水堂珍珠奶茶完整繁體中文案例與成片）
- **[nutcelvischen-jpg/blendy-hero-skill](https://github.com/nutcelvischen-jpg/blendy-hero-skill)** — 零框架單檔全螢幕多口味輪播 Hero 網頁 × Google Flow Nano Banana 3 2×2 透明圖集換膚 Skill
- **[nutcelvischen-jpg/nano-banana-3-prompting](https://github.com/nutcelvischen-jpg/nano-banana-3-prompting)** — Google Cloud 官方《Ultimate Nano Banana 3 Prompting Guide》Agent Skill
