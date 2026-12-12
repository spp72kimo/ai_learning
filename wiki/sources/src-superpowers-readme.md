---
title: Superpowers README
type: source
source_type: other
author: Jesse Vincent 與 Prime Radiant
raw: raw/2026-12-12-superpowers-readme.md
tags: [軟體開發, AI 輔助開發, AI 代理, 技能]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers README

> **來源說明**：GitHub 專案 `obra/superpowers` 的 README（https://github.com/obra/superpowers），2026-12-12 從 main 分支原文下載。這是專案作者寫的一手說明，但也帶有推廣自家工具的立場。

## 一句話總結

[[superpowers|Superpowers]] 是一套給 AI 程式代理用的開發方法論。它由一組可組合、會自動觸發的[[agent-skills|技能（skills）]]構成，強迫代理照「釐清需求 → 寫規格 → 寫計畫 → 子代理執行 → 審查」的流程做事，不能一開始就寫程式。

## 重點

1. **不讓代理直接寫程式**：代理一發現你要做東西，會先退一步問你真正想做什麼，從對話中整理出規格，再切成短到讀得完的段落給你確認（[[src-superpowers-readme]]）。
2. **計畫要寫到「熱心但沒品味的新手」也能照做**：原文說計畫要清楚到「a junior engineer with poor taste, no judgement, no project context, and an aversion to testing」都能執行，並強調真正的紅綠燈 [[tdd|TDD]]、YAGNI（You Aren't Gonna Need It）和 DRY。
3. **子代理驅動開發（subagent-driven development）**：你說「go」之後，每個任務派一個全新的子代理去做，做完就審查再往下。原文說代理「連續自主工作幾個小時不偏離計畫」並不少見。
4. **七步基本流程**：brainstorming → writing-plans → using-git-worktrees → subagent-driven-development 或 executing-plans → test-driven-development → requesting-code-review → finishing-a-development-branch。
5. **技能是強制的**：「The agent checks for relevant skills before any task. Mandatory workflows, not suggestions.」技能會自動觸發，使用者不用特別呼叫。
6. **跨工具**：支援 Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot CLI、OpenCode 等十多種代理工具，每個工具要分別安裝。技能更新必須在所有支援的代理上都能運作。
7. **四條理念**：測試先行、系統化勝過臨時發揮、以簡單為首要目標、拿出證據而不是只聲稱完成（Evidence over claims）。

## 技能清單（整理自原文）

| 類別 | 技能 | 作用 |
|---|---|---|
| 測試 | test-driven-development | RED-GREEN-REFACTOR 循環 |
| 除錯 | systematic-debugging | 四階段找根本原因 |
| 除錯 | verification-before-completion | 確認真的修好了 |
| 除錯 | diagnosing-superpowers | 根據對話紀錄找出這次哪裡出錯 |
| 協作 | brainstorming | 動手前問出真正的意圖 |
| 協作 | writing-plans | 寫詳細的實作計畫 |
| 協作 | executing-plans | 在同一個上下文執行，最後審查一次 |
| 協作 | subagent-driven-development | 每個任務一個子代理，逐一審查（規格符合度＋程式品質） |
| 協作 | dispatching-parallel-agents | 平行派出多個子代理 |
| 協作 | requesting-code-review / receiving-code-review | 請求審查、回應審查意見 |
| 協作 | using-git-worktrees | 開獨立分支工作區 |
| 協作 | finishing-a-development-branch | 決定 merge、PR 或保留 |
| 後設 | writing-skills | 依最佳做法寫新技能（含測試方法） |
| 後設 | using-superpowers | 技能系統的入門 |

## 值得注意的主張

- 「Deletes code written before tests.」：test-driven-development 技能會**刪掉**先於測試寫出的程式碼，比一般 TDD 說法更強硬。
- 兩種執行模式有取捨：每個任務派新子代理並逐一審查「最徹底」，在同一個對話內執行、最後整體審查一次「最便宜」。
- 技能本身也要測試：技能行為用 Quorum 評估工具（superpowers-evals）測試，writing-skills 技能包含測試方法。
- 貢獻規則：專案一般不接受新增技能的 PR，也不接受代理替別人回報的 issue 寫的修正 PR（除非維護者要求）。
- 遙測（telemetry）：brainstorming 的視覺輔助功能會從官網載入 logo，附帶 Superpowers 版本號；可用 `SUPERPOWERS_DISABLE_TELEMETRY` 關閉。

## 與本知識庫的關聯（推論）

Superpowers 把 [[src-tdd-vs-sdd]] 講的「SDD 當藍圖、TDD 當護欄」做成可以安裝的代理流程：brainstorming 和 writing-plans 是規格與計畫階段，test-driven-development 和 verification-before-completion 是護欄。README 本身沒有用「SDD」這個詞。本知識庫的 `CLAUDE.md` 加上 `scripts/lint.py`，也是同一個思路：先寫規則，再用自動檢查確認 LLM 照規則做。（推論）

## 影響的頁面

- 新增：本頁、[[superpowers]]、[[agent-skills]]
- 更新：[[tdd]]、[[sdd]]、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- README 是作者自述，「自主工作幾小時不偏離計畫」等效果沒有附數據。可以找使用者的實際心得或評測。
- 作者的首發文章（https://blog.fsck.com/2025/10/09/superpowers/）可能說明設計動機，值得 ingest。
- 各技能的 `SKILL.md`（例如 `skills/test-driven-development/SKILL.md`、`skills/brainstorming/SKILL.md`）是實際規則，比 README 更具體。
