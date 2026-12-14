---
title: 代理技能（Agent Skills）
type: concept
tags: [AI 代理, 技能, AI 輔助開發]
sources: ["[[src-all-code-is-slop-talk]]", "[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-superpowers-tdd-skill]]", "[[src-superpowers-brainstorming-skill]]", "[[src-agent-mistakes-into-checks]]", "[[src-claude-code-parallel-agents]]", "[[src-claude-code-batch-command]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-12
updated: 2026-12-14
---

# 代理技能（Agent Skills）

## 定義

把一套工作方法寫成 AI 代理可以載入的指示。觸發方式有兩種：[[superpowers|Superpowers]] 的技能在符合條件的情境自動觸發，它把技能描述為「composable skills」，也就是一組可組合的技能，加上一段確保代理會使用它們的啟動指令（[[src-superpowers-readme]]）。[[pstack]] 的技能則設成只能由使用者輸入斜線指令呼叫（[[src-pstack-skills-selected]]）。

## 重點

- **自動觸發**：在 Superpowers 裡，使用者不用特別呼叫，代理看到情境符合（例如「要開始做新東西」）就會啟用對應技能（[[src-superpowers-readme]]）。
- **強制而非建議**：Superpowers 讓代理在任何任務前先檢查相關技能，並把技能視為必須遵守的流程（[[src-superpowers-readme]]）。
- **可以串成流程**：多個技能前後銜接，例如 brainstorming 產出設計，writing-plans 接著把設計拆成任務（[[src-superpowers-readme]]）。
- **技能也要測試**：Superpowers 有專門的 writing-skills 技能說明怎麼寫和測試技能，並用評估工具檢查技能行為（[[src-superpowers-readme]]）。作者的做法是派子代理在有壓力的真實情境下測試（例如「正式環境每分鐘損失 5,000 美元，要先查技能嗎？」），代理沒照做就加強寫法；Claude 把這稱為「技能的 TDD」。用問答題考子代理則測不出真實行為（[[src-superpowers-announcement]]）。
- **代理能自己寫技能**：Superpowers 最早的技能之一就是「如何建立技能」；也可以把一本書交給代理，請它萃取出原本不知道的可重用技能（[[src-superpowers-announcement]]）。
- **用說服原則寫技能**：作者刻意運用 Cialdini 的說服原則（權威、承諾、稀少性等），讓代理更守規矩（[[src-superpowers-announcement]]）。test-driven-development 技能的全大寫鐵律、「No exceptions」、預先反駁藉口的表格就是例子（[[src-superpowers-tdd-skill]]）。
- **觸發描述決定何時啟用**：技能開頭的 description 寫明使用時機，例如 brainstorming 是「You MUST use this before any creative work」，TDD 是「Use when implementing any feature or bugfix」（[[src-superpowers-brainstorming-skill]]、[[src-superpowers-tdd-skill]]）。
- **有彈性的規則**：brainstorming 技能讓需求已經清楚的小事直接做，只有缺資訊時才進入對話（[[src-superpowers-brainstorming-skill]]）。
- **也可以只能手動呼叫**：[[pstack]] 讀過的技能都在 frontmatter 設 `disable-model-invocation: true`，模型不會自己觸發，要使用者輸入斜線指令（[[src-pstack-skills-selected]]）。它的入口技能 `/poteto-mode` 會依任務自動呼叫其他技能，所以使用者通常只要記得一個指令（[[src-pstack-readme-guide]]）。
- **技能要能縮減**：pstack 的 `/no-prose` 盤點 skills、rules、`CLAUDE.md`，把能強制執行的規則改寫成 lint 或測試，刪掉重複的文字；常駐的根檔只留檢查抓不到的規則，特定任務的判斷移到按需載入的技能（[[src-pstack-skills-selected]]）。
- **啟動指令的弱點**：在 Hermes Agent 這類沒有壓縮後掛鉤（hook）的工具裡，長對話被壓縮後會失去啟動指令，技能可能不再觸發，要開新對話（[[src-superpowers-readme]]）。

## 與其他概念的關係

- [[sdd|SDD]]：技能等於把「做事的規格」交給代理，和 SDD「先給 AI 明確規則」的想法相同。（推論）
- [[tdd|TDD]]：Superpowers 的 test-driven-development 技能把 TDD 從建議變成代理必須遵守的規則（[[src-superpowers-readme]]）。
- [[trust-pyramid|信任金字塔]]：[[lauren-tan|Lauren Tan]] 把 skills、AGENTS.md、rules 檔都歸在最窄的「文字規則」層，因為它們要靠模型詮釋。她主張 agent 犯錯時，先改程式碼設計或寫確定性檢查，最後才加文字規則（[[src-agent-mistakes-into-checks]]）。
- [[pstack]]：另一個技能框架。它的技能修改也要經過盲測，被測的 agent 不能知道自己在被評估（[[src-pstack-readme-guide]]）。
- [[llm-wiki|LLM Wiki]]：本知識庫的 `CLAUDE.md` 是一份常駐規則，技能則是依情境載入的規則，兩者都是用文件約束 LLM 的行為。（推論）「讀一本書、萃取新知、寫成文件」也和 LLM Wiki 的 ingest 是同一個動作，只是產出給代理執行而不是給人閱讀。（推論）

## 矛盾與未解問題

- **路線上的張力**：Superpowers 用說服原則把技能寫得更強硬，讓代理守規矩（[[src-superpowers-announcement]]）。[[trust-pyramid|信任金字塔]]則認為文字規則是最後手段，能寫成檢查或改設計的就不該留在文字層（[[src-agent-mistakes-into-checks]]）。兩者不一定衝突：Superpowers 規範的多半是工作流程，例如先寫測試、先釐清需求，這類流程很難寫成確定性檢查（推論）。

其他未解問題：用說服手法讓代理守規矩，會不會讓它在不該堅持時過度堅持？[[lauren-tan|Lauren Tan]] 觀察到相近的現象：agent 會對一個小修正反應過度，把它當成永遠不能打破的硬規則；agent 也會把文件、註解、rules、skills 當成替自己「不做對的事」辯護的地方（[[src-all-code-is-slop-talk]]）。這是文字規則層特有的風險，確定性檢查沒有這個問題（推論）。[[claude-code|Claude Code]] 本身也有內建技能，例如 [[batch-command|`/batch`]]（[[src-claude-code-parallel-agents]]、[[src-claude-code-batch-command]]），但 Claude Code 的技能怎麼定義、怎麼載入，仍缺來源說明。

## 來源

- [[src-all-code-is-slop-talk]]
- [[src-pstack-readme-guide]]
- [[src-pstack-skills-selected]]
- [[src-superpowers-readme]]
- [[src-superpowers-announcement]]
- [[src-superpowers-tdd-skill]]
- [[src-superpowers-brainstorming-skill]]
- [[src-agent-mistakes-into-checks]]
- [[src-claude-code-parallel-agents]]
- [[src-claude-code-batch-command]]
