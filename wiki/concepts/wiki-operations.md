---
title: Wiki 的三種操作：Ingest、Query、Lint
type: concept
tags: [知識管理, 工作流程]
sources: ["[[src-llm-wiki-idea]]"]
created: 2026-12-12
updated: 2026-12-12
---

# Wiki 的三種操作：Ingest、Query、Lint

## 定義

[[llm-wiki|LLM Wiki]] 日常運作的三種操作（[[src-llm-wiki-idea]]）。本知識庫的具體步驟寫在 `CLAUDE.md` 第 7 節。

## 重點

### Ingest（匯入）

把新來源放進原始資料區，請 LLM 處理：閱讀 → 和使用者討論重點 → 寫摘要頁 → 更新 index → 更新相關的實體與概念頁 → 在 log 追加紀錄。**一個來源可能動到 10～15 頁**。作者偏好一次一個、親自參與，也可以批次處理（[[src-llm-wiki-idea]]）。

### Query（查詢）

對 wiki 提問，LLM 找頁面、讀頁面、附引用回答。答案可以是 markdown、比較表、[[marp|Marp]] 投影片、matplotlib 圖表。關鍵洞見：**好的答案要存回 wiki**，讓探索也能累積，而不是消失在聊天紀錄裡（[[src-llm-wiki-idea]]）。

### Lint（健康檢查）

定期檢查：頁面間矛盾、被新來源推翻的舊主張、孤兒頁、被提及卻沒有頁面的概念、缺少的交叉引用、可以用網路搜尋補齊的資料缺口（[[src-llm-wiki-idea]]）。

## 與其他概念的關係

- 每次操作都會記入 [[index-and-log|log.md]]；ingest 還會更新 index.md。

## 矛盾與未解問題

目前沒有。

## 來源

- [[src-llm-wiki-idea]]
