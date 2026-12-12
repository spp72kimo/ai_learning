---
title: 測試驅動開發（TDD）
type: concept
tags: [軟體開發, 測試, AI 輔助開發]
sources: ["[[src-tdd-vs-sdd]]", "[[src-superpowers-readme]]"]
created: 2026-12-12
updated: 2026-12-12
---

# 測試驅動開發（Test-Driven Development, TDD）

## 定義

一種行之有年的開發方法：在寫功能程式碼**之前**先寫自動化測試，反轉傳統「先寫程式、後補測試」的順序，用測試確保程式邏輯正確（[[src-tdd-vs-sdd]]）。

## 重點

- **紅燈 → 綠燈 → 重構**（Red-Green-Refactor）循環（[[src-tdd-vs-sdd]]）：
  1. 紅燈：針對即將實作的功能寫單元或整合測試，因為功能還沒做，測試必然失敗。
  2. 綠燈：寫「剛好能讓測試通過」的最精簡程式碼，先求邏輯正確。
  3. 重構：在測試維持通過的保護下整理結構、消除重複、提升可讀性。
- **價值**：程式碼層級的正確性與可回歸性；修改功能時能立刻發現哪裡壞了（[[src-tdd-vs-sdd]]）。
- **主要產出**：單元測試與整合測試程式碼（[[src-tdd-vs-sdd]]）。
- **AI 時代的角色**：當作護欄，驗證 AI 生成的程式碼沒有寫歪（[[src-tdd-vs-sdd]]）。
- **寫成代理的強制規則**：[[superpowers|Superpowers]] 的 test-driven-development 技能要求代理「寫失敗的測試 → 看它失敗 → 寫最少的程式碼 → 看它通過 → commit」，而且會**刪掉先於測試寫出的程式碼**（[[src-superpowers-readme]]）。

## 與其他概念的關係

- [[sdd|SDD]]：層次不同、可以疊加。SDD 定義要做什麼，TDD 依規格寫測試、檢驗實作（[[src-tdd-vs-sdd]]）。
- [[agent-skills|代理技能]]：Superpowers 把 TDD 做成自動觸發、必須遵守的技能（[[src-superpowers-readme]]）。
- [[bdd|BDD]]：常和 TDD、SDD 並列比較；BDD 問「真實情境是什麼」，TDD 問「邏輯是否正確」（[[src-tdd-vs-sdd]] 引用的 CSDN 文章摘要）。

## 矛盾與未解問題

目前沒有矛盾。來源有 AI 彙整的二手資料，以及 Superpowers 的工具說明；尚缺經典一手來源（如 Kent Beck 的著作）。

## 來源

- [[src-tdd-vs-sdd]]
- [[src-superpowers-readme]]
