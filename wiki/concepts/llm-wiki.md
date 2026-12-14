---
title: LLM Wiki
type: concept
tags: [知識管理, LLM, 個人知識庫]
sources: ["[[src-llm-wiki-idea]]", "[[src-tdd-vs-sdd]]"]
created: 2026-12-12
updated: 2026-12-14
---

# LLM Wiki

## 定義

一種建立個人知識庫的模式：由 LLM 逐步撰寫並維護一份**持久、結構化、互相連結的 markdown wiki**，位於使用者與原始來源之間（[[src-llm-wiki-idea]]）。

## 重點

- **三層架構**（[[src-llm-wiki-idea]]）：
  - 原始來源：使用者整理的文件，**不可修改**，是事實依據。
  - Wiki：LLM 產生的 markdown 頁面（摘要、實體、概念、比較、綜述），由 LLM 全權負責。
  - Schema：如 `CLAUDE.md` 或 `AGENTS.md`，規定結構、慣例與流程，讓 LLM 成為「有紀律的 wiki 維護者」而非一般聊天機器人。
- **操作**：見 [[wiki-operations]]。
- **導航**：見 [[index-and-log]]。
- **工具搭配**：以 [[obsidian|Obsidian]] 瀏覽，整個 wiki 就是一個 git repo，自帶版本歷史。
- **與 RAG 的差別**：見 [[rag]]。

## 與其他概念的關係

- 對照組：[[rag|RAG]]（每次重新檢索、沒有累積）。
- 思想前身：[[memex|Memex]]。
- 本知識庫（`ai_learning`）本身就是一個 LLM Wiki 的實作，規則寫在 repo 根目錄的 `CLAUDE.md`。
- [[sdd|規格驅動開發（SDD）]]：schema 層的角色和 SDD 的規格很像，都是給 AI 的單一事實來源與契約，先框定規則與禁止事項，避免 AI 腦補（[[src-tdd-vs-sdd]]，推論）。早先把 lint 比作 [[tdd|TDD]] 的事後檢驗；更精確的說法是 lint 檢查形式、測試檢查行為，兩者互補（推論，見 [[lint]]）。

## 矛盾與未解問題

目前沒有矛盾。未解問題：LLM 寫錯或幻覺時，錯誤可能被後續頁面引用而擴散（推論）。

## 來源

- [[src-llm-wiki-idea]]
- [[src-tdd-vs-sdd]]
