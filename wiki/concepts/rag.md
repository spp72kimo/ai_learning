---
title: 檢索增強生成（RAG）
type: concept
tags: [LLM, 檢索]
sources: ["[[src-llm-wiki-idea]]"]
created: 2026-12-12
updated: 2026-12-12
---

# 檢索增強生成（Retrieval-Augmented Generation, RAG）

## 定義

使用者上傳一批文件，LLM 在**查詢當下**檢索相關片段（chunks），再據此生成答案（[[src-llm-wiki-idea]]）。

## 重點

- 例子：NotebookLM、ChatGPT 的檔案上傳、大多數 RAG 系統（[[src-llm-wiki-idea]]）。
- 可以用，但**沒有累積**：每次提問 LLM 都要重新找片段、重新拼湊；需要綜合五份文件的細緻問題，每次都得從頭來（[[src-llm-wiki-idea]]）。

## 與其他概念的關係

- [[llm-wiki|LLM Wiki]] 是針對 RAG「沒有累積」這個缺點提出的替代做法：知識編譯一次後持續更新。
- 兩者不互斥：wiki 長大後，可以在 wiki 頁面上再加搜尋工具（如 [[qmd]]）（[[src-llm-wiki-idea]]）。

## 矛盾與未解問題

目前只有一個來源，且該來源是從批評的角度描述 RAG。需要補充 RAG 支持者的觀點或原始論文，避免偏頗。

## 來源

- [[src-llm-wiki-idea]]
