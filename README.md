# Nano Banana 3 用法全指南（含 ChatGPT Images 2.6 同提示詞橫測 & 教學實作庫）

> **從「平面 AI 抽卡」走向「直接進 Photoshop / Figma / 3D 管線接著幹活」的完整實戰教學指南。**  
> 本倉庫收錄 8 組同提示詞實測對比（附指令、耗時、解析度、Alpha 占比與翻車剖析）、Gemini 作圖空間 6 大實拍爆改玩法、HEX 實拍控色／實例分割／3D 法線貼圖、`@品牌風格` 工作台模板，以及課堂可直接跑的 Alpha 檢核腳本。

[![Guide](https://img.shields.io/badge/Docs-7_Chapters-1C6BA0?style=flat-square)](docs/02-8-benchmarks-nb3-vs-gpt26.md)
[![Teaching Labs](https://img.shields.io/badge/Classroom-4_Hands--On_Labs-C47A3A?style=flat-square)](docs/06-decision-guide-and-teaching-lab.md)
[![Alpha QA Tool](https://img.shields.io/badge/Script-verify__alpha__layers.py-2F3E2E?style=flat-square)](scripts/verify_alpha_layers.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-141414?style=flat-square)](LICENSE)

---

## 📚 原文引用（Citation）

本教學指南整理、補充指令與教學結構化筆記自 **Adrian Punk (`@AdrianPunk115`)** 於 2026 年 12 月 10 日發布的長文實測：

> **Adrian Punk (`@AdrianPunk115`). (2026, December 10).** *巨详细！Nano Banana 3用法全指南（含Image2.6 横测）* [X Article].  
> 原文連結：https://x.com/AdrianPunk115/status/2130996414348234799

詳細 APA / BibTeX 引用與同系列課程連結請見 [docs/citations.md](docs/citations.md)。

---

## ⚡ 8 組同提示詞實測一覽表（Nano Banana 3 vs ChatGPT Images 2.6）

| 實測場景 | Nano Banana 3 實測結果 | ChatGPT Images 2.6 實測結果 | 關鍵教學結論 |
| :--- | :--- | :--- | :--- |
| **1. 中文海報＋HEX 色號** | `35.2s` · `1752×2336` · 留白克制如獨立雜誌 | `21.7s` · `1086×1448` · 速度更快、主體飽滿 | NB3 勝在印刷級清晰度與留白；2.6 勝在社媒直出速度 |
| **2. 局部換道具＋改標題** | `37.3s` · **自動刪陶瓷杯柄並補全牛皮紙小票** | `20.1s` · **翻車：深綠陶瓷柄焊死在玻璃杯上** | NB3 空間遮擋補全遠勝 2.6，商業改稿不穿幫 |
| **3. 一句話拆 3 透明圖層** | `86.3s` · 吐 3 張 `1752×2336` 原位 PNG (`0% / 94.5% / 95.3%`) | 卡 2 分鐘吐假棋盤格拼圖（無拆層功能） | **NB3 獨家王牌**：原座標對齊，直進 PS / Figma |
| **4. 透明貼紙＋換拉絲銀** | `71.1s→55.5s` · `2048×2048` 3/4 立體 (`64.9%→64.9%`) | `23.2s→29.2s` · `1312×1199` 正視圖 (`35.0%→34.5%`) | 兩者皆真透明（Alpha=0）；NB3 輪廓零飄移且更立體 |
| **5. 1:1 微信循環 GIF** | 網頁版選 GIF 禁用 `1:1/3:4/4:3`，跑 `9:16` (`2.4 MB`) | `71.6s` · **`411×402` (`486 KB`) 1:1 開箱直用** | **2.6 完勝**：做 1:1 微信動圖暫時不能退掉 2.6 |
| **6. 聯網中文建築資訊圖** | 須加「不要輸出代碼」；`51.3s` 出 `2720×1530` 圖鑑 | `41.4s` · `1672×941` 一次聯網補齊冷門史實 | 聯網省心看 2.6；大屏銳利文字圖鑑看 NB3 |
| **7. 日系膠片人像** | 膚質自然無磨皮感，白瓷磚與自然光通透 | 柔焦顆粒過重，偏發灰發黃 AI 濾鏡味 | 人像寫實與色彩耐看度 **NB3 完勝** |
| **8. 3D 表面法線貼圖** | `2048×2048` · 頂綠／左青／正藍紫朝向正確 | `1254×1254` · 頂面誤畫藍紫，淪為發光濾鏡 | 做 3D / 遊戲 / 影視重打光必用 **NB3** |

👉 查看每組的完整可用 Prompt、實測成圖細節與避坑剖析：**[docs/02-8-benchmarks-nb3-vs-gpt26.md](docs/02-8-benchmarks-nb3-vs-gpt26.md)**

---

## 🖼️ Google Flow（Nano Banana 3）課堂實跑成果牆（`0 積分`實測）

全部圖片均於內建瀏覽器 **Google Flow（`Nano Banana 3` · `2K` · `Thinking: High` · `0 credits`）** 按本指南指令實際跑出，學生可對照指令直接預覽輸出效果（原生透明圖層與貼紙保留真實 RGBA PNG 可供下載測試）：

| 1. 中文海報＋品牌色號 | 2. 局部換杯＋自動補小票 | 3A. 圖層 0 自動補全底圖 | 3B. 圖層 1 真透明 PNG (`91.0%`) |
| :---: | :---: | :---: | :---: |
| <img src="images/test01_coffee_poster.jpg" width="200" alt="Test 1"> | <img src="images/test02_local_edit_iced.jpg" width="200" alt="Test 2"> | <img src="images/test03_layer0_bg.jpg" width="200" alt="Test 3 Layer 0"> | <img src="images/test03_layer1_subject.png" width="200" alt="Test 3 Layer 1"> |

| 4A. 原生透明貼紙 (`63.9% Alpha`) | 4B. 保輪廓改拉絲銀 (`63.9% Alpha`) | 7. 日系膠片人像 (Portra 400) | 8. 3D 表面法線貼圖 |
| :---: | :---: | :---: | :---: |
| <img src="images/test04a_camera_olive.png" width="200" alt="Test 4A"> | <img src="images/test04b_camera_silver.png" width="200" alt="Test 4B"> | <img src="images/test07_film_portrait.jpg" width="200" alt="Test 7"> | <img src="images/test08_normal_map.jpg" width="200" alt="Test 8"> |

| 6. 16:9 建築對照手繪資訊圖（防呆指令：`不要輸出代碼，直接出圖`） |
| :---: |
| <img src="images/test06_arch_infographic.jpg" width="680" alt="Test 6 Architectural Infographic"> |

---

## 📖 章節目錄（教學指南全集）

| 章節 | 內容重點 |
| :--- | :--- |
| **[01｜核心更新與 API 定價](docs/01-whats-new-and-pricing.md)** | 12/8 更新 5 大突破、為何叫板 Photoshop，以及 NB3 (`$0.0336–$0.0504`) vs GPT 2.6 Token 計價全對比 |
| **[02｜8 組同提示詞橫測詳解](docs/02-8-benchmarks-nb3-vs-gpt26.md)** | 含完整可複製指令、指令出來會長什麼樣、實測秒數／解析度／穿幫點與避坑咒語（「不要輸出代碼，直接出圖」） |
| **[03｜Gemini 作圖空間 6 大玩法](docs/03-gemini-workspace-6-workflows.md)** | 6 大頻道操作路徑：`@bluehour` 救陰天、爆改溫室、一鍵換俯拍、瑞士網格巨字穿插、時尚 Lookbook、互動選擇卡片 HEX 改色 |
| **[04｜底層專業能力與 API](docs/04-pro-vision-and-api-features.md)** | 實拍照片 HEX 改色（含玻璃透視第二排沙發）、自訂字體、實例分割（1 豆 3 喝）、深度估計、3D 法線、SVG 與 8K 超分 |
| **[05｜「創建品牌風格」實戰](docs/05-brand-style-workshop.md)** | 從單一墨鏡猴 Logo 延展成獨立茶飲品牌 `@punktea`：兩張基準圖指令＋工作台配置＋一句話三套商業物料 |
| **[06｜選型決策與 4 個課堂實驗](docs/06-decision-guide-and-teaching-lab.md)** | 誰可以退訂 ChatGPT vs 誰該保留＋明天上課可直接帶做的 4 個 Hands-On Labs |
| **[07｜引用與延伸閱讀](docs/citations.md)** | 原文 APA / BibTeX 引用與相關教學倉庫連結 |

---

## 🛠️ 課堂附贈工具與模板

1. **品牌視覺準則 Markdown 模板：** [`templates/brand-style-guidelines-template.md`](templates/brand-style-guidelines-template.md)  
   直接改寫品牌名稱、5 色 HEX 與禁止項，上傳至 Gemini「庫 → 樣式 → 準則」即可建立專屬 `@brand`。
2. **Alpha 真透明與圖層對齊驗證腳本：** [`scripts/verify_alpha_layers.py`](scripts/verify_alpha_layers.py)  
   課堂現場檢查 AI 輸出的是「真 Alpha 透明通道 (`alpha=0`)」還是「實心假灰白棋盤格」，並一鍵生成棋盤格預覽圖：
   ```bash
   python scripts/verify_alpha_layers.py layer0.png layer1.png layer2.png --preview qa_checkerboard.jpg
   ```

---

## 🔗 搭配課程使用的同系列倉庫

- **[nutcelvischen-jpg/nano-banana-3-prompting](https://github.com/nutcelvischen-jpg/nano-banana-3-prompting)** — Google Cloud 官方《Ultimate Nano Banana 3 Prompting Guide》Agent Skill（Thinking 等級、攝影師簡報公式、Keep Clause 多輪編輯原則）。
- **[nutcelvischen-jpg/flow-brand-tvc](https://github.com/nutcelvischen-jpg/flow-brand-tvc)** — `Gemini 4 Neon + Google Flow` 三層混合 TVC 商業大片 Agent Skill（含春水堂珍珠奶茶 1080×1920 50fps 完整案例）。
