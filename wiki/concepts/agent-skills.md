---
title: 代理技能（Agent Skills）
type: concept
tags: [AI 代理, 技能, AI 輔助開發]
sources: ["[[src-superpowers-readme]]"]
created: 2026-12-12
updated: 2026-12-12
---

# 代理技能（Agent Skills）

## 定義

把一套工作方法寫成 AI 代理可以載入的指示，讓代理在符合條件的情境自動套用。[[superpowers|Superpowers]] 把它描述為「composable skills」：一組可組合的技能，加上一段確保代理會使用它們的啟動指令（[[src-superpowers-readme]]）。

## 重點

- **自動觸發**：使用者不用特別呼叫，代理看到情境符合（例如「要開始做新東西」）就會啟用對應技能（[[src-superpowers-readme]]）。
- **強制而非建議**：Superpowers 讓代理在任何任務前先檢查相關技能，並把技能視為必須遵守的流程（[[src-superpowers-readme]]）。
- **可以串成流程**：多個技能前後銜接，例如 brainstorming 產出設計，writing-plans 接著把設計拆成任務（[[src-superpowers-readme]]）。
- **技能也要測試**：Superpowers 有專門的 writing-skills 技能說明怎麼寫和測試技能，並用評估工具檢查技能行為（[[src-superpowers-readme]]）。
- **啟動指令的弱點**：在 Hermes Agent 這類沒有壓縮後掛鉤（hook）的工具裡，長對話被壓縮後會失去啟動指令，技能可能不再觸發，要開新對話（[[src-superpowers-readme]]）。

## 與其他概念的關係

- [[sdd|SDD]]：技能等於把「做事的規格」交給代理，和 SDD「先給 AI 明確規則」的想法相同。（推論）
- [[tdd|TDD]]：Superpowers 的 test-driven-development 技能把 TDD 從建議變成代理必須遵守的規則（[[src-superpowers-readme]]）。
- [[llm-wiki|LLM Wiki]]：本知識庫的 `CLAUDE.md` 是一份常駐規則，技能則是依情境載入的規則，兩者都是用文件約束 LLM 的行為。（推論）

## 矛盾與未解問題

目前沒有矛盾。目前唯一來源是 Superpowers 的 README，它只描述自己的用法；其他代理工具（例如 Claude Code 本身）怎麼定義和載入技能，尚待其他來源補充。

## 來源

- [[src-superpowers-readme]]
