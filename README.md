# Nano Banana 3 用法全指南（含 ChatGPT Images 2.6 同提示词横测 & 教学实操库）

> **从「平面 AI 抽卡」走向「直接进 Photoshop / Figma / 3D 管线接着干活」的完整实战教学指南。**  
> 本仓库收录 8 组同提示词实测对比（附指令、耗时、分辨率、Alpha 占比与翻车剖析）、Gemini 作图空间 6 大实拍爆改玩法、HEX 实拍控色／实例分割／3D 法线贴图、`@品牌风格` 工作台模板，以及课堂可直接跑的 Alpha 检核脚本。

[![Guide](https://img.shields.io/badge/Docs-7_Chapters-1C6BA0?style=flat-square)](docs/02-8-benchmarks-nb3-vs-gpt26.md)
[![Teaching Labs](https://img.shields.io/badge/Classroom-4_Hands--On_Labs-C47A3A?style=flat-square)](docs/06-decision-guide-and-teaching-lab.md)
[![Alpha QA Tool](https://img.shields.io/badge/Script-verify__alpha__layers.py-2F3E2E?style=flat-square)](scripts/verify_alpha_layers.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-141414?style=flat-square)](LICENSE)

---

## 📚 原文引用（Citation）

本教学指南整理、补充指令与教学结构化笔记自 **Adrian Punk (`@AdrianPunk115`)** 于 2026 年 12 月 10 日发布的长文实测：

> **Adrian Punk (`@AdrianPunk115`). (2026, December 10).** *巨详细！Nano Banana 3用法全指南（含Image2.6 横测）* [X Article].  
> 原文链接：https://x.com/AdrianPunk115/status/2130996414348234799

详细 APA / BibTeX 引用与同系列课程链接请见 [docs/citations.md](docs/citations.md)。

---

## ⚡ 8 组同提示词实测一览表（Nano Banana 3 vs ChatGPT Images 2.6）

| 实测场景 | Nano Banana 3 实测结果 | ChatGPT Images 2.6 实测结果 | 关键教学结论 |
| :--- | :--- | :--- | :--- |
| **1. 中文海报＋HEX 色号** | `35.2s` · `1752×2336` · 留白克制如独立杂志 | `21.7s` · `1086×1448` · 速度更快、主体饱满 | NB3 胜在印刷级清晰度与留白；2.6 胜在社媒直出速度 |
| **2. 局部换道具＋改标题** | `37.3s` · **自动删陶瓷杯柄并补全牛皮纸小票** | `20.1s` · **翻车：深绿陶瓷柄焊死在玻璃杯上** | NB3 空间遮挡补全远胜 2.6，商业改稿不穿帮 |
| **3. 一句话拆 3 透明图层** | `86.3s` · 吐 3 张 `1752×2336` 原位 PNG (`0% / 94.5% / 95.3%`) | 卡 2 分钟吐假棋盘格拼图（无拆层功能） | **NB3 独家王牌**：原座标对齐，直进 PS / Figma |
| **4. 透明贴纸＋换拉丝银** | `71.1s→55.5s` · `2048×2048` 3/4 立体 (`64.9%→64.9%`) | `23.2s→29.2s` · `1312×1199` 正视图 (`35.0%→34.5%`) | 两者皆真透明（Alpha=0）；NB3 轮廓零飘移且更立体 |
| **5. 1:1 微信循环 GIF** | 网页版选 GIF 禁用 `1:1/3:4/4:3`，跑 `9:16` (`2.4 MB`) | `71.6s` · **`411×402` (`486 KB`) 1:1 开箱直用** | **2.6 完胜**：做 1:1 微信动图暂时不能退掉 2.6 |
| **6. 联网中文建筑信息图** | 须加「不要输出代码」；`51.3s` 出 `2720×1530` 图鉴 | `41.4s` · `1672×941` 一次联网补齐冷门史实 | 联网省心看 2.6；大屏锐利文本图鉴看 NB3 |
| **7. 日系胶片人像** | 肤质自然无磨皮感，白瓷砖与自然光通透 | 柔焦颗粒过重，偏发灰发黄 AI 滤镜味 | 人像写实与色彩耐看度 **NB3 完胜** |
| **8. 3D 表面法线贴图** | `2048×2048` · 顶绿／左青／正蓝紫朝向正确 | `1254×1254` · 顶面误画蓝紫，沦为发光滤镜 | 做 3D / 游戏 / 影视重打光必用 **NB3** |

👉 查看每组的完整可用 Prompt、实测成图细节与避坑剖析：**[docs/02-8-benchmarks-nb3-vs-gpt26.md](docs/02-8-benchmarks-nb3-vs-gpt26.md)**

---

## 🖼️ Google Flow（Nano Banana 3）课堂实跑成果墙（`0 积分`实测）

全部图片均于内置浏览器 **Google Flow（`Nano Banana 3` · `2K` · `Thinking: High` · `0 credits`）** 按本指南指令实际跑出，学生可对照指令直接预览输出效果（原生透明图层与贴纸保留真实 RGBA PNG 可供下载测试）：

| 1. 中文海报＋品牌色号 | 2. 局部换杯＋自动补小票 | 3A. 图层 0 自动补全底图 | 3B. 图层 1 真透明 PNG (`91.0%`) |
| :---: | :---: | :---: | :---: |
| <img src="images/test01_coffee_poster.jpg" width="200" alt="Test 1"> | <img src="images/test02_local_edit_iced.jpg" width="200" alt="Test 2"> | <img src="images/test03_layer0_bg.jpg" width="200" alt="Test 3 Layer 0"> | <img src="images/test03_layer1_subject.png" width="200" alt="Test 3 Layer 1"> |

| 4A. 原生透明贴纸 (`63.9% Alpha`) | 4B. 保轮廓改拉丝银 (`63.9% Alpha`) | 7. 日系胶片人像 (Portra 400) | 8. 3D 表面法线贴图 |
| :---: | :---: | :---: | :---: |
| <img src="images/test04a_camera_olive.png" width="200" alt="Test 4A"> | <img src="images/test04b_camera_silver.png" width="200" alt="Test 4B"> | <img src="images/test07_film_portrait.jpg" width="200" alt="Test 7"> | <img src="images/test08_normal_map.jpg" width="200" alt="Test 8"> |

| 6. 16:9 建筑对照手绘信息图（防呆指令：`不要输出代码，直接出图`） |
| :---: |
| <img src="images/test06_arch_infographic.jpg" width="680" alt="Test 6 Architectural Infographic"> |

---

## 📖 章节目录（教学指南全集）

| 章节 | 内容重点 |
| :--- | :--- |
| **[01｜内核更新与 API 定价](docs/01-whats-new-and-pricing.md)** | 12/8 更新 5 大突破、为何叫板 Photoshop，以及 NB3 (`$0.0336–$0.0504`) vs GPT 2.6 Token 计价全对比 |
| **[02｜8 组同提示词横测详解](docs/02-8-benchmarks-nb3-vs-gpt26.md)** | 含完整可拷贝指令、指令出来会长什么样、实测秒数／分辨率／穿帮点与避坑咒语（「不要输出代码，直接出图」） |
| **[03｜Gemini 作图空间 6 大玩法](docs/03-gemini-workspace-6-workflows.md)** | 6 大频道操作路径：`@bluehour` 救阴天、爆改温室、一键换俯拍、瑞士网格巨字穿插、时尚 Lookbook、交互选择卡片 HEX 改色 |
| **[04｜底层专业能力与 API](docs/04-pro-vision-and-api-features.md)** | 实拍照片 HEX 改色（含玻璃透视第二排沙发）、自订字体、实例分割（1 豆 3 喝）、深度估计、3D 法线、SVG 与 8K 超分 |
| **[05｜「创建品牌风格」实战](docs/05-brand-style-workshop.md)** | 从单一墨镜猴 Logo 延展成独立茶饮品牌 `@punktea`：两张基准图指令＋工作台配置＋一句话三套商业物料 |
| **[06｜选型决策与 4 个课堂实验](docs/06-decision-guide-and-teaching-lab.md)** | 谁可以退订 ChatGPT vs 谁该保留＋明天上课可直接带做的 4 个 Hands-On Labs |
| **[07｜引用与延伸阅读](docs/citations.md)** | 原文 APA / BibTeX 引用与相关教学仓库链接 |

---

## 🛠️ 课堂附赠工具与模板

1. **品牌视觉准则 Markdown 模板：** [`templates/brand-style-guidelines-template.md`](templates/brand-style-guidelines-template.md)  
   直接改写品牌名称、5 色 HEX 与禁止项，上传至 Gemini「库 → 样式 → 准则」即可创建专属 `@brand`。
2. **Alpha 真透明与图层对齐验证脚本：** [`scripts/verify_alpha_layers.py`](scripts/verify_alpha_layers.py)  
   课堂现场检查 AI 输出的是「真 Alpha 透明信道 (`alpha=0`)」还是「实心假灰白棋盘格」，并一键生成棋盘格预览图：
   ```bash
   python scripts/verify_alpha_layers.py layer0.png layer1.png layer2.png --preview qa_checkerboard.jpg
   ```

---

## 🔗 搭配课程使用的同系列仓库

- **[nutcelvischen-jpg/nano-banana-3-prompting](https://github.com/nutcelvischen-jpg/nano-banana-3-prompting)** — Google Cloud 官方《Ultimate Nano Banana 3 Prompting Guide》Agent Skill（Thinking 等级、摄影师演示文稿公式、Keep Clause 多轮编辑原则）。
- **[nutcelvischen-jpg/flow-brand-tvc](https://github.com/nutcelvischen-jpg/flow-brand-tvc)** — `Gemini 4 Neon + Google Flow` 三层混合 TVC 商业大片 Agent Skill（含春水堂珍珠奶茶 1080×1920 50fps 完整案例）。
