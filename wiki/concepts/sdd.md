---
title: 規格驅動開發（SDD）
type: concept
tags: [軟體開發, 規格, AI 輔助開發]
sources: ["[[src-tdd-vs-sdd]]", "[[src-superpowers-readme]]", "[[src-superpowers-brainstorming-skill]]", "[[src-pstack-readme-guide]]"]
created: 2026-12-12
updated: 2026-12-14
---

# 規格驅動開發（Spec-Driven Development, SDD）

也寫作 Specification-Driven Development。

## 定義

在開發前先撰寫清晰、結構化且**可驗證**的技術規格，把它當作整個專案（以及與 AI 協作）的契約與單一事實來源（Single Source of Truth）（[[src-tdd-vs-sdd]]）。

## 重點

- **規格內容**：API 介面、資料模型、輸入輸出限制、錯誤處理、驗收標準（[[src-tdd-vs-sdd]]）。
- **主要產出**：規格文件，例如 OpenAPI、資料模型、驗收條件（[[src-tdd-vs-sdd]]）。
- **關注層級**：系統全局、API 契約、資料結構與業務邊界（[[src-tdd-vs-sdd]]）。
- **為何在 AI 時代受重視**：隨 Claude Code、Cursor 等 AI 輔助開發工具興起。沒有明確規格時 AI 容易自行腦補細節，功能堆疊後規則互相衝突；SDD 先框定「做什麼、不做什麼」，避免專案失控（[[src-tdd-vs-sdd]]）。
- **和傳統文件的差別**：規格要精確到「可驗證」甚至「可執行」，而不是寫完就束之高閣（[[src-tdd-vs-sdd]]）。
- **AI 時代的角色**：藍圖，讓 AI 明確知道系統目的與規則（[[src-tdd-vs-sdd]]）。
- **工具實例**：[[superpowers|Superpowers]] 讓代理先問出需求、整理成規格分段給使用者確認，再寫出每個任務都有檔案路徑和驗證步驟的計畫，之後才動手（[[src-superpowers-readme]]）。README 沒有用「SDD」這個詞，但流程符合 SDD 的做法。（推論）
- **規格寫什麼**：Superpowers 的 brainstorming 技能規定完整設計文件要涵蓋意圖與原因、目標、非目標、反目標（技術上能動但算失敗的情況）、限制、做法比較，寫到一個能幹的建造者不用回頭問就能規劃的程度；寫完再派子代理扮演建造者檢查（[[src-superpowers-brainstorming-skill]]）。
- **核准閘門**：設計被核准之前不能寫程式、建專案或裝套件（[[src-superpowers-brainstorming-skill]]）。

## 與其他概念的關係

- [[tdd|TDD]]：SDD 負責「精確表達需求」，TDD 負責「持續檢驗實作」；測試是驗收標準的具體化產物（[[src-tdd-vs-sdd]]）。
- [[agent-skills|代理技能]]：把做事規則交給代理的一種形式。（推論）
- [[bdd|BDD]]：常與 SDD 並列比較（[[src-tdd-vs-sdd]]）。
- [[llm-wiki|LLM Wiki]]：LLM Wiki 的 schema 層（如本知識庫的 `CLAUDE.md`）就是一份 SDD 式規格，給 LLM 明確規則與禁止事項，避免它腦補。（推論）

## 矛盾與未解問題

**反對先寫規格的立場**：[[lauren-tan|Lauren Tan]] 在 [[pstack]] 的 README 說「我不相信規劃，最好的規格就是程式碼」，pstack 因此刻意沒有規劃技能；有疑問就做原型來回答，設計定案後才寫計畫（[[src-pstack-readme-guide]]）。這和 SDD 先寫規格再讓 AI 實作的順序相反（[[src-tdd-vs-sdd]]）。兩者不一定衝突：pstack 的提示詞仍要寫明目標和可檢查的完成條件，這接近可驗證規格的精神（推論）。

未解問題：規格要寫到多細才算「可驗證」？Superpowers 給的一個答案是「建造者拿到就能規劃、不必回頭問」（[[src-superpowers-brainstorming-skill]]），但這是可執行性，不完全等於可驗證。（推論）和傳統需求規格書差在哪？唯一來源是 AI 彙整的二手資料，尚缺 SDD 工具（如 GitHub Spec Kit）的一手說明。

## 來源

- [[src-tdd-vs-sdd]]
- [[src-superpowers-readme]]
- [[src-superpowers-brainstorming-skill]]
- [[src-pstack-readme-guide]]
