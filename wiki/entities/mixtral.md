---
title: Mixtral
type: entity
tags: [LLM, 模型, MoE]
sources: ["[[src-what-is-moe]]", "[[src-nemo-mixtral]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Mixtral

## 簡介

Mistral AI 開發的開源大型語言模型系列，採用[[mixture-of-experts|混合專家（MoE）]]架構，更精確地說是稀疏混合專家（Sparse MoE, SMoE）（[[src-nemo-mixtral]]）。它被列為主流 MoE 模型之一（[[src-what-is-moe]]）。

| 型號 | 發布時間 | 專家路由 | 總參數 | 激活參數 | 授權 |
|---|---|---|---|---|---|
| Mixtral-8x7B | 2023 年 12 月 | 每個 token 從 8 組專家中選 2 組 | 來源未提供 | 來源未提供 | Apache 2.0 |
| Mixtral-8x22B | 2024 年 4 月 | 來源未說明 | 141B | 39B | 來源未說明 |

（表格整理自 [[src-nemo-mixtral]]）

## 重點

- **Mixtral-8x7B** 是 Mistral AI 的第二個主力模型，也是最早一批效能好又開源的 SMoE 之一。它和前一代 Mistral 7B 最大的差別在於多了**路由網路（router）**，每個 token 只經過 8 組專家中的 2 組。這樣模型可以變大、變強，成本和延遲卻不會跟著大幅增加（[[src-nemo-mixtral]]）。
- **Mixtral-8x22B** 只用 141B 總參數裡的 39B 來運算，大約是 28%。這是 MoE「總參數 vs 激活參數」的清楚實例（[[src-nemo-mixtral]]；百分比是自行計算）。
- **名稱的意思**：「8x7B」看起來像 8 個 7B 模型，但專家只取代 FFN 層、注意力層是共用的，所以總參數會小於 8×7B。8x22B 的 141B 小於 8×22=176B，可以佐證這一點（推論，待論文確認）。
- **訓練工具**：NVIDIA NeMo 2.0 搭配 NeMo-Run，提供兩種尺寸的預訓練與微調範本（[[src-nemo-mixtral]]）。
- **一手資料**：論文〈Mixtral of Experts〉（arXiv 2401.04088）（[[src-nemo-mixtral]]）。

## 與本知識庫的關係

目前是 [[mixture-of-experts|MoE]] 最具體的實例：有明確的專家數（8）、每次選幾個（2）和參數數字。它的論文是補齊 MoE 一手資料的首選（推論）。

## 相關頁面

- [[mixture-of-experts]]、[[deepseek]]

## 來源

- [[src-what-is-moe]]
- [[src-nemo-mixtral]]
