---
title: index.md 與 log.md
type: concept
tags: [知識管理, 導航]
sources: ["[[src-llm-wiki-idea]]"]
created: 2026-12-12
updated: 2026-12-14
---

# index.md 與 log.md

## 定義

[[llm-wiki|LLM Wiki]] 的兩個特殊導航檔，用途不同（[[src-llm-wiki-idea]]）：

| | index.md | log.md |
|---|---|---|
| 導向 | 內容 | 時間 |
| 內容 | 每頁一行：連結＋一句話摘要，依類別分節 | 只能往後追加的事件紀錄 |
| 何時更新 | 每次 ingest | 每次 ingest、query、lint |
| 用途 | 回答問題時先讀 index 找頁面 | 了解最近做了什麼 |

## 重點

- 在約 100 個來源、數百頁的規模下，只靠 index 就很好用，不需要 embedding 式 [[rag|RAG]] 基礎設施（[[src-llm-wiki-idea]]）。
- log 每筆用固定前綴，例如 `## [2026-04-02] ingest | Article Title`，就能用 `grep "^## \[" log.md | tail -5` 取出最近 5 筆（[[src-llm-wiki-idea]]）。
- 本知識庫的實作：[[index]]、[[log]]。log 依月份分檔（`wiki/logs/log-YYYY-MM.md`），`log.md` 只當入口頁，避免單一檔案無限變長（本知識庫的做法，非來源主張）。

## 與其他概念的關係

- 規模更大時可改用搜尋工具 [[qmd]]。

## 矛盾與未解問題

目前沒有。

## 來源

- [[src-llm-wiki-idea]]
