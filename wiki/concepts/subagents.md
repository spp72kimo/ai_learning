---
title: 子代理（Subagents）
type: concept
tags: [AI 代理, 子代理, 平行代理, claude-code]
sources: ["[[src-claude-code-parallel-agents]]", "[[src-claude-code-worktrees]]", "[[src-claude-code-batch-command]]", "[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-superpowers-brainstorming-skill]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 子代理（Subagents）

## 定義

子代理是主對話在同一個工作階段裡委派出去的工作者：它在自己的 context 裡做支線任務，做完只把摘要回傳給開它的對話（[[src-claude-code-parallel-agents]]）。在 [[claude-code|Claude Code]] 的五種[[parallel-agents|平行代理]]方式中，它對應「Claude 在一個對話裡委派」這種協調方式（[[src-claude-code-parallel-agents]]）。

## 重點

### 主要用途是保護 context

- 官方給的使用時機是：支線任務會把搜尋結果、log、檔案內容灌進主對話，而這些內容之後用不到（[[src-claude-code-parallel-agents]]）。
- 所以子代理首先是為了讓主對話保持乾淨，加速只是附帶效果；同時跑多個子代理，token 用量會倍增（[[src-claude-code-parallel-agents]]）。不是任務多就該開（推論）。

### 溝通與隔離

- **只回報給開它的對話**：子代理之間不互傳訊息；要互傳訊息、共用任務清單的是代理團隊（[[src-claude-code-parallel-agents]]）。
- **檔案隔離靠 worktree**：在自訂子代理的 frontmatter 加 `isolation: worktree`，每個子代理各開一個 [[git-worktree|worktree]]。結束時乾淨就馬上刪；有變更就保留，等定期清理（sweep）在超過 `cleanupPeriodDays` 後移除，仍有未提交、未推送的工作時不刪（[[src-claude-code-worktrees]]）。

### 相關變體

- **背景子代理**：可以輸入 `@` 加名稱首字查看具名背景子代理，`/tasks` 列出目前工作階段的背景項目，包括已完成的子代理（[[src-claude-code-parallel-agents]]）。
- **分叉子代理（forked subagent）**：繼承完整對話 context，用 `/subtask` 開；`/fork` 則是把整個工作階段複製成背景工作階段（[[src-claude-code-parallel-agents]]）。
- **很多子代理的組合**：[[batch-command|`/batch`]] 把大改動拆給 5 到 30 個背景子代理，各自在 worktree 裡改、跑測試、開 PR（[[src-claude-code-batch-command]]）；dynamic workflows 用腳本跑大量子代理並交叉檢查結果（[[src-claude-code-parallel-agents]]）。

### 在 Superpowers 裡的用法

[[superpowers|Superpowers]] 把子代理用在好幾個地方：

- **逐任務實作**：`subagent-driven-development` 每個任務派一個全新的子代理去做，做完審查規格符合度與程式品質，再往下一個；`dispatching-parallel-agents` 則平行派出多個子代理（[[src-superpowers-readme]]）。
- **測試技能**：派子代理在有壓力的真實情境下測試技能會不會被遵守（[[src-superpowers-announcement]]）。
- **檢查設計文件**：派一個新的子代理扮演「拿到文件就要開工的人」來讀，找出設計文件的漏洞（[[src-superpowers-brainstorming-skill]]）。

README 也指出取捨：每個任務派新子代理並逐一審查最徹底，在同一個對話裡執行、最後整體審查一次最便宜（[[src-superpowers-readme]]）。

## 與其他概念的關係

- [[parallel-agents|平行代理]]：子代理是五種平行方式之一，也是 `/batch` 和 dynamic workflows 的基本單位（[[src-claude-code-parallel-agents]]）。
- [[git-worktree]]：子代理要同時改檔案時，用 worktree 做隔離（[[src-claude-code-worktrees]]）。
- [[agent-skills|代理技能]]：Superpowers 的技能大量派子代理執行與檢查；`/batch` 本身也是一個派子代理的技能（[[src-superpowers-readme]]、[[src-claude-code-parallel-agents]]）。
- [[trust-pyramid|信任金字塔]]：用新的子代理審查或試讀，是把「驗證」交給另一個沒有共用 context 的代理（推論）。

## 矛盾與未解問題

- 官方把子代理的主要用途寫成「保護主對話的 context」，Superpowers 則主要用它「逐任務實作」。兩者不矛盾，但說明子代理的用途比官方總覽頁的一句話更廣（推論，見 [[parallel-agents]]）。
- 自訂子代理的 frontmatter 除了 `isolation` 還有哪些欄位、怎麼定義，目前沒有來源。
- 對本知識庫來說，批次 ingest 時可以每個來源派一個子代理寫摘要，但 index、log、overview 是共用檔案，要由主對話統一寫（推論，[[src-claude-code-parallel-agents]] 的疑問與後續）。

## 來源

- [[src-claude-code-parallel-agents]]
- [[src-claude-code-worktrees]]
- [[src-claude-code-batch-command]]
- [[src-superpowers-readme]]
- [[src-superpowers-announcement]]
- [[src-superpowers-brainstorming-skill]]
