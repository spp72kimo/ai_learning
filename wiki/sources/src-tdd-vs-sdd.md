---
title: 甚麼是 TDD 和 SDD？
type: source
source_type: other
author: Perplexity（AI 生成的回答，彙整多篇網路文章）
raw: raw/2026-12-12-tdd-vs-sdd.md
tags: [軟體開發, AI 輔助開發, 測試, 規格]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# 甚麼是 TDD 和 SDD？

> **可信度註記**：這是 Perplexity 的 AI 回答，不是原創文章。它引用了約 10 篇二手來源（digital.ai、hogantechs、iThome 鐵人賽、CSDN、Substack、課程頁等），屬於「AI 彙整的二手資料」。原文中的引用標記（如 `digital+2`）只標出網域，多數主張無法直接對應到具體段落。

## 一句話總結

[[tdd|測試驅動開發（TDD）]]是先寫會失敗的測試、再寫程式讓它通過；[[sdd|規格驅動開發（SDD）]]是先寫結構化、可驗證的規格當作契約。兩者層次不同、可以疊加：SDD 負責「精確表達需求」，TDD 負責「持續檢驗實作」。

## 重點

1. **TDD 的循環**：紅燈（先寫必然失敗的測試）→ 綠燈（寫剛好能通過的最精簡程式碼）→ 重構（在測試保護下整理結構）。價值在於程式碼層級的正確性與可回歸性。
2. **SDD 的核心**：把模糊需求轉成結構化規格，內容包含 API 介面、資料模型、輸入輸出限制、錯誤處理、驗收標準；這份規格是「單一事實來源」（Single Source of Truth），也是程式碼必須滿足的契約。
3. **SDD 隨 AI 輔助開發興起**：在 Claude Code、Cursor 等工具普及後備受重視。沒有明確規格時，AI 會自行腦補細節，功能疊加後規則互相衝突；SDD 先框定「做什麼、不做什麼」。
4. **規格要「可驗證」甚至「可執行」**：針對過去「文件寫完就束之高閣」的問題。
5. **AI 時代的分工**：SDD 是藍圖，讓 AI 知道系統目的與規則；TDD 是護欄，驗證 AI 生成的程式碼沒有寫歪。
6. **搭配範例（登入鎖定）**：先用 SDD 寫契約——「偵測到 3 次登入失敗後鎖定帳號 15 分鐘，記錄每次失敗的 IP、時間戳記與 User-Agent」；再用 TDD 依規格寫測試（模擬連續 3 次錯誤密碼後驗證帳號被鎖定），最後讓工程師或 AI 寫最小程式碼通過並重構。

## 比較表（整理自原文）

| 比較面向 | TDD | SDD |
| --- | --- | --- |
| 核心起點 | 先寫會失敗的測試 | 先寫結構化、可驗證的規格 |
| 關注層級 | 程式碼細節與邏輯正確性 | 系統全局、API 契約、資料結構、業務邊界 |
| 主要產出 | 單元測試、整合測試 | 規格文件（OpenAPI、資料模型、驗收條件） |
| AI 時代角色 | 護欄 | 藍圖 |

## 值得注意的主張

- 「測試是驗收標準的具體化產物」——引用 cloud.baidu 的說法：規格定義要做什麼，測試把驗收標準落成可執行的檢查。
- SDD 能「避免 AI 自行決定細節，等功能不斷堆疊後才發現規則互相衝突」（引自 iThome 鐵人賽文章摘要）。
- 引用清單中多次出現 [[bdd|BDD（行為驅動開發）]]，例如 hogantechs〈BDD vs TDD vs SDD〉、CSDN〈當 SDD 遇見 BDD〉，但回答本文沒有解釋 BDD。
- 原文把 SDD 同時寫成 Specification-Driven 與 Spec-Driven Development，兩者指同一件事。

## 與本知識庫的關聯（推論）

本知識庫的 `CLAUDE.md` 本質上就是一份 SDD 式的規格：它是 LLM 行為的單一事實來源，明定頁面格式、命名規則與「不做什麼」（禁止事項），目的正是避免 LLM 自行腦補。[[llm-wiki|LLM Wiki]] 的 schema 層和 SDD 共享同一個想法：先給 AI 明確規則，再讓它動手。而 `lint` 有點像 TDD 的測試——事後檢查產出是否仍符合規則。（推論）

## 影響的頁面

- 新增：本頁、[[tdd]]、[[sdd]]、[[bdd]]
- 更新：[[llm-wiki]]、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 這是 AI 彙整的二手資料。值得找一手來源：Kent Beck《Test-Driven Development: By Example》（TDD 的經典）；GitHub Spec Kit 或 Kiro 等 SDD 工具的官方說明。
- BDD 和 SDD 的界線在哪？hogantechs 那篇提到 Discovery、MVP、Hot Fix、Production 四種場景各用哪一種，可以 ingest 原文。
- SDD 的規格要寫到多細才算「可驗證」？和傳統的需求規格書（SRS）差在哪？
