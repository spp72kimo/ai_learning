---
title: NVIDIA NeMo 使用手冊：Mixtral
type: source
source_type: article
author: NVIDIA（NeMo Framework 官方文件）
raw: raw/2026-12-14-nemo-mixtral.md
tags: [LLM, 模型, MoE, Mixtral]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# NVIDIA NeMo 使用手冊：Mixtral

> **剪存註記**：原始 clipping 的標題是「To override the data argument」，和內容不符，應該是 Web Clipper 抓錯了標題。實際內容是 NVIDIA NeMo Framework 使用手冊裡 Mixtral 頁的開頭三段（網址 `docs.nvidia.com/nemo-framework/user-guide/latest/llms/mixtral.html.md`），後面的程式碼範例沒有剪進來。這是廠商的官方文件，不是 Mistral AI 的一手資料，但有附上論文和官方公告的連結。

## 一句話總結

[[mixtral|Mixtral]] 是 Mistral AI 推出的開源稀疏混合專家模型（SMoE），有 8x7B 和 8x22B 兩種尺寸。NVIDIA 用 NeMo 2.0 為這兩種尺寸提供預訓練和微調的範本。

## 重點

### Mixtral-8x7B

- **2023 年 12 月**發布，是 Mistral AI 的第二個主力模型（marquee model）。
- 是最早一批**效能好又開源（Apache 2.0）**的稀疏混合專家模型（Sparse Mixture of Experts, SMoE）之一。
- 和前一代 **Mistral 7B** 最大的差別是加了**路由網路（router network）**：每個 token 只會被送進 8 組參數（專家）中的 2 組。
- 好處：模型可以表現更好、規模大很多，但成本和延遲不會跟著大幅增加。
- 技術細節見論文〈Mixtral of Experts〉（arXiv 2401.04088）。

### Mixtral-8x22B

- **2024 年 4 月**發布，是 Mistral AI 的第二個 SMoE 模型。
- **總參數 141B，每次只使用 39B 激活參數**。原文說它在同等規模中提供「無可比擬的成本效益」。這是官方公告的說法（mistral.ai/news/mixtral-8x22b）。

### NeMo 的支援

- 文件中的 `mixtral` 指 8x7B，`mixtral_8x22b` 指 8x22B。
- 用 NeMo 2.0 和 NeMo-Run 為兩種尺寸提供**預訓練**和**微調**範本（recipes）。範本會設定一個 `run.Partial`，對應 `nemo.collections.llm` 的 API 函式。

## 值得注意的主張

- 「最早一批效能好又開源的 SMoE」：這是 NVIDIA 文件的說法，原文沒有拿其他模型比較。
- 8x22B 的「unparalleled cost efficiency」是轉述 Mistral 官方公告的行銷用語，沒有附上數據。
- 「8x7B」這個名字容易讓人以為總參數是 8×7=56B，但原文只說「8 組專家中選 2 組」，沒有提到 8x7B 的總參數量和激活參數量。實際上專家只取代 FFN 層、注意力層是共用的，所以總參數應該會小於 56B（推論，依 [[mixture-of-experts]] 的「MoE 取代 FFN 層」推得；確切數字待論文確認）。同樣地，8x22B 的 141B 也小於 8×22=176B，和這個推論一致（推論）。

## 影響的頁面

- 新增：本頁
- 更新：[[mixtral]]（補上開發者、兩種尺寸、發布時間、參數量、授權）、[[mixture-of-experts]]（實例與參數數字）、[[index]]、[[log]]

## 疑問與後續

- 8x7B 的總參數量和激活參數量是多少？最好去讀論文〈Mixtral of Experts〉（arXiv 2401.04088）。這也是 [[src-what-is-moe]] 想找的一手 MoE 資料。
- Mixtral 的路由網路怎麼訓練？有沒有處理專家負載不平均的問題？
- 原文頁面後面的程式碼範例（例如覆寫 data 參數的方法）沒有剪進來。如果之後想實際用 NeMo 微調，需要重新剪存完整頁面。
