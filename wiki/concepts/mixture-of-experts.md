---
title: 混合專家模型（MoE）
type: concept
tags: [LLM, 模型架構, MoE]
sources: ["[[src-what-is-moe]]", "[[src-nemo-mixtral]]", "[[src-mixtral-of-experts]]", "[[src-what-is-sparsity]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 混合專家模型（Mixture of Experts, MoE）

## 定義

一種神經網路架構：把模型的一部分拆成多個「專家」子網路，由門控網路依輸入內容動態挑選少數專家參與計算。藉由**稀疏激活（Sparse Activation）**擴大模型容量，同時壓低運算成本（[[src-what-is-moe]]）。

在[[sparsity|稀疏性]]的分類中，MoE 屬於**激活稀疏**：權重全部保留，每次只動態啟動一部分。另一類**權重稀疏**（剪枝）則是把權重永久移除（[[src-what-is-sparsity]]）。

## 重點

### 運作原理

- **位置**：通常取代 Transformer 中的**前饋神經網路（FFN）層**（[[src-what-is-moe]]）。
- **專家網路（Experts）**：多個獨立子網路，在訓練中逐漸專精於特定類型的特徵、語法或領域知識（[[src-what-is-moe]]）。
- **門控網路（Gating Network / Router）**：替每個 token 計算各專家的權重分數，以 **Top-K 路由**只選分數最高的 K 個專家（例如 K=2）運算，其他專家這次不參與（[[src-what-is-moe]]）。
- **比喻**：醫院分科門診，分診台只派最對症的 1～2 位醫師，不是全院會診（[[src-what-is-moe]]）。

```
token → 門控網路 → 分數：專家1 0.6｜專家2 0.3｜專家3 0.05｜… 
                   → Top-2 → 只跑專家1、專家2 → 依權重合併輸出
```

（示意圖為依原文描述自行繪製。「依權重合併輸出」原本是推論，[[src-mixtral-of-experts]] 證實了：MoE 層的輸出是被選中專家輸出的加權和。）

- **門控公式**（Mixtral 的做法）：$G(x) = \text{Softmax}(\text{TopK}(x \cdot W_g))$，輸出 $y = \sum_i G(x)_i \cdot E_i(x)$。門控網路就是一個線性層；沒被選中的專家權重為 0，不必計算（[[src-mixtral-of-experts]]）。
- **K 是控制算力的超參數**：專家數 n 增加、K 不變時，參數量會變大，運算成本卻幾乎不變（[[src-mixtral-of-experts]]）。

### 稀疏 vs 稠密

- **稠密（Dense）模型**：每次推理激活 100% 參數，運算量隨總參數量線性增加（[[src-what-is-moe]]）。
- **MoE**：運算量主要取決於「激活參數量」，可以大幅增加總參數量而不顯著增加單次推論算力（[[src-what-is-moe]]）。
- 因此要區分兩個數字：**總參數量**（模型知道多少、佔多少記憶體）與**激活參數量**（每個 token 實際算多少）。例如 DeepSeek 據引用摘要為 6710 億／370 億（[[src-what-is-moe]]）；Mixtral-8x7B 為 47B／13B（[[src-mixtral-of-experts]]）；Mixtral-8x22B 為 141B／39B（[[src-nemo-mixtral]]）。

### 代價

- **記憶體沒省**：無法預知下一個 token 路由到哪些專家，所有專家權重都得常駐記憶體；部署時依總參數量與量化位元數估算記憶體（[[src-what-is-moe]]）。Mixtral 論文的說法一致：記憶體成本與稀疏參數量成正比（[[src-mixtral-of-experts]]）。這也是激活稀疏和權重稀疏的差別：剪枝能縮小模型，MoE 不行（[[src-what-is-sparsity]]；兩者的對比是推論，見 [[sparsity]]）。
- **路由有額外負擔**：MoE 比較適合批次處理；用專家平行（Expert Parallelism）分散到多張 GPU 時，還要處理負載平衡（[[src-mixtral-of-experts]]）。

### 實例

- [[deepseek|DeepSeek]] 系列、[[mixtral|Mixtral]]；GPT-4 被外界普遍認為採用類似架構，但未證實（[[src-what-is-moe]]）。
- Mixtral-8x7B 是具體的 Top-K 例子：路由網路讓每個 token 從 8 組專家中只選 2 組（K=2），以 Apache 2.0 開源（[[src-nemo-mixtral]]）。

## 與其他概念的關係

- 上位概念：[[sparsity|稀疏性]]。MoE 是激活稀疏的一種，和 ReLU、Top-K 稀疏激活同類。
- 和知識庫既有的主題（[[llm-wiki|LLM Wiki]]、[[rag|RAG]]、AI 輔助開發）沒有直接關聯：MoE 是**模型內部**的架構，那些是**使用模型**的方法。
- 可以類比的地方（推論）：MoE 的門控網路「只派最相關的專家」，和 [[rag|RAG]]「只取最相關的片段」都是「別把全部東西都搬出來，只用相關的部分」的思路；但 MoE 是在模型參數層級、訓練時學會的，RAG 是在外部文件層級、查詢時檢索的。

## 矛盾與未解問題

- **專家到底有沒有依領域分工？兩邊說法矛盾**：
  - [[src-what-is-moe]]（AI 彙整的二手資料）：專家在訓練中會「專精於特定類型的特徵、語法或領域知識」。
  - [[src-mixtral-of-experts]]（一手論文，只分析 Mixtral）：在 ArXiv、生物、哲學等領域，專家的分配幾乎一樣，**看不出依主題分工**；選擇比較對應語法（例如程式碼縮排、`self`）。
  - 兩者重疊的只有「語法」。「領域知識」這一點，目前唯一的實證是反面的。但論文只分析了一個模型，不能直接推到所有 MoE（推論）。
- 一手資料目前只有 Mixtral 論文。它用的是 Top-2 的通用 MoE 做法，但沒說明路由器怎麼訓練、有沒有負載平衡損失。
- [[src-what-is-moe]] 沒解釋門控網路如何學會分派，也沒提專家使用不平均的問題。Mixtral 論文只在專家平行的段落提到負載平衡是挑戰，也沒有說明訓練時怎麼處理（[[src-mixtral-of-experts]]）。

## 來源

- [[src-what-is-moe]]
- [[src-nemo-mixtral]]
- [[src-mixtral-of-experts]]
- [[src-what-is-sparsity]]
