---
title: 稀疏性（Sparsity）
type: concept
tags: [LLM, 模型架構, 稀疏性]
sources: ["[[src-what-is-sparsity]]", "[[src-what-is-moe]]", "[[src-mixtral-of-experts]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 稀疏性（Sparsity）

## 定義

模型的權重矩陣、神經元輸出或運算路徑中，絕大多數數值為 0 或不參與計算，只有少數關鍵元素非零。相對概念是**稠密（Dense）**：幾乎所有參數都參與每一次運算（[[src-what-is-sparsity]]）。

比喻：稠密模型是每來一個案件就全員加班，稀疏模型只叫最相關的少數人處理（[[src-what-is-sparsity]]）。

## 重點

### 兩種稀疏性

| | 權重稀疏（Weight Sparsity） | 激活稀疏（Activation Sparsity） |
|---|---|---|
| 做法 | 剪枝（Pruning）或 L1 正則化，把不重要的權重永久設為 0 或移除 | 權重保留，每次推論只動態啟動少數神經元或子網路 |
| 隨輸入改變？ | 否，靜態 | 是，不同 token 啟動不同組合 |
| 例子 | SparseGPT、Wanda、NVIDIA 結構化剪枝 | [[mixture-of-experts\|MoE]]（如 [[mixtral\|Mixtral]]）、ReLU、Top-K 稀疏激活（Q-Sparse） |

（整理自 [[src-what-is-sparsity]]）

### 好處

- **省算力**：跳過零值運算，減少 FLOPs 與能耗。NVIDIA A100 的 Tensor Core 支援 50% 結構化稀疏，吞吐量最高翻倍（[[src-what-is-sparsity]]）。
- **大容量、低成本**：MoE 用激活稀疏擴大總參數量，單次只付少數專家的計算（[[src-what-is-sparsity]]、[[src-what-is-moe]]）。
- **縮小模型**：權重剪枝搭配稀疏矩陣格式，可以減少儲存與記憶體頻寬（[[src-what-is-sparsity]]）。

### 兩種稀疏性省的東西不一樣

- 權重稀疏把權重真的移除，所以**算力和記憶體都可能省**（[[src-what-is-sparsity]]）。
- 激活稀疏（MoE）的權重都還在，**只省算力，記憶體沒省**：所有專家都要常駐記憶體（[[src-what-is-moe]]、[[src-mixtral-of-experts]]）。
- 所以談「稀疏能省記憶體」時，要先問是哪一種稀疏（推論）。

### 代價

- 剪枝過度會明顯傷害語言理解與推理能力（[[src-what-is-sparsity]]）。
- GPU 擅長規整的稠密矩陣，**非結構化稀疏**（零值分布零散）很難直接加速。實務上要用**結構化稀疏**或專用框架，才能把理論省下的算力變成實際速度（[[src-what-is-sparsity]]）。

## 與其他概念的關係

- [[mixture-of-experts|混合專家模型（MoE）]]是激活稀疏的一種，也是目前知識庫裡唯一有詳細資料的稀疏技術。
- 「只用相關的部分」這個思路，和 [[rag|RAG]] 只取相關片段相似，但層級不同（推論，見 [[mixture-of-experts]]）。

## 矛盾與未解問題

- 目前沒有矛盾。唯一來源是 AI 彙整的二手資料，A100「吞吐量最高翻倍、不犧牲精度」等數字還沒有一手資料佐證。
- 原文沒解釋 ReLU 為什麼算激活稀疏，也沒說明 SparseGPT、Wanda、Q-Sparse 的具體做法。

## 來源

- [[src-what-is-sparsity]]
- [[src-what-is-moe]]
- [[src-mixtral-of-experts]]
