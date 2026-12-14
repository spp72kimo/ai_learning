---
title: Mixtral
type: entity
tags: [LLM, 模型, MoE]
sources: ["[[src-what-is-moe]]", "[[src-nemo-mixtral]]", "[[src-mixtral-of-experts]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Mixtral

## 簡介

Mistral AI 開發的開源大型語言模型系列，採用[[mixture-of-experts|混合專家（MoE）]]架構，更精確地說是稀疏混合專家（Sparse MoE, SMoE）（[[src-nemo-mixtral]]）。它被列為主流 MoE 模型之一（[[src-what-is-moe]]）。一手資料是 Mistral AI 的論文〈Mixtral of Experts〉（[[src-mixtral-of-experts]]）。

| 型號 | 發布時間 | 專家路由 | 總參數 | 激活參數 | 授權 |
|---|---|---|---|---|---|
| Mixtral-8x7B | 2023 年 12 月 | 每層、每個 token 從 8 個專家中選 2 個 | 47B | 13B | Apache 2.0 |
| Mixtral-8x22B | 2024 年 4 月 | 來源未說明 | 141B | 39B | 來源未說明 |

（8x7B 的參數與路由出自 [[src-mixtral-of-experts]]；發布時間與 8x22B 出自 [[src-nemo-mixtral]]）

## 重點

### 架構（8x7B）

- 架構和 Mistral 7B 相同，只是每一層的前饋（FFN）區塊都換成 8 個專家的 MoE 層。每個專家是一個 SwiGLU 前饋區塊（[[src-mixtral-of-experts]]）。
- 路由器是一個線性層，算出 8 個分數後只取前 2 高的分數做 softmax，再用得到的權重把 2 個專家的輸出加權相加（[[src-mixtral-of-experts]]）。
- 主要規格：32 層、dim 4096、32 個注意力頭（8 個 KV 頭）、上下文 32k、詞彙量 32000（[[src-mixtral-of-experts]]）。
- **名稱和參數量不一樣**：「8x7B」不等於 56B，實際總參數是 47B，因為只有 FFN 是專家，注意力層由所有專家共用（[[src-mixtral-of-experts]]；「注意力層共用」是從「只有 FFN 換成 MoE」推得，先前在 [[src-nemo-mixtral]] 頁提出的推論得到證實）。8x22B 的 141B 也小於 176B，道理相同（推論）。

### 表現

- 激活參數只有 Llama 2 70B 的五分之一，大多數評測卻追平或超越它，也追平或超越 GPT-3.5。數學、程式碼和多語言（法、德、西、義）贏得特別多；閱讀理解則沒贏（[[src-mixtral-of-experts]]）。
- 32k 上下文中的 passkey 檢索達到 100% 正確（[[src-mixtral-of-experts]]）。
- **Mixtral 8x7B – Instruct**：經過 SFT 與 DPO 微調，MT-Bench 8.30 分，LMSys Arena Elo 1121，2023 年 12 月時高於 GPT-3.5-Turbo、Claude-2.1 和 Gemini Pro（[[src-mixtral-of-experts]]）。
- 以上都是 Mistral 自己重跑的評測（[[src-mixtral-of-experts]]）。

### 部署

- 推論算力看 13B 激活參數，記憶體看 47B 總參數（[[src-mixtral-of-experts]]）。
- 路由會帶來額外負擔，比較適合批次處理；批次小時速度快，批次大時吞吐量高（[[src-mixtral-of-experts]]）。
- 工具：vLLM（整合 Megablocks）、NVIDIA TensorRT-LLM（[[src-mixtral-of-experts]]）；NVIDIA NeMo 2.0 有預訓練與微調範本（[[src-nemo-mixtral]]）。

### 路由分析：專家不是依主題分工

- 在 ArXiv、生物、哲學等不同領域的文本上，專家的分配比例幾乎一樣，**看不出依主題分工的現象**（[[src-mixtral-of-experts]]）。
- 專家選擇比較對應**語法**：例如 Python 的 `self`、程式碼的縮排，常被分到固定的專家（[[src-mixtral-of-experts]]）。
- 連續的 token 常被分到同一個專家，在中間層和最後一層尤其明顯。這種局部性可以拿來做快取，但做專家平行時也可能讓某些專家過載（[[src-mixtral-of-experts]]）。

## 與本知識庫的關係

目前是 [[mixture-of-experts|MoE]] 最完整、有一手資料的實例。它的路由分析直接反駁了 [[src-what-is-moe]]「專家專精於領域知識」的說法（見 [[mixture-of-experts]] 的「矛盾與未解問題」）。

## 相關頁面

- [[mixture-of-experts]]、[[deepseek]]

## 來源

- [[src-what-is-moe]]
- [[src-nemo-mixtral]]
- [[src-mixtral-of-experts]]
