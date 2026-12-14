---
title: 平行代理（同時跑多個 AI 代理）
type: concept
tags: [AI 代理, 平行代理, 子代理, claude-code]
sources: ["[[src-claude-code-parallel-agents]]", "[[src-claude-code-worktrees]]", "[[src-what-is-git-worktree]]", "[[src-superpowers-readme]]", "[[src-claude-code-batch-command]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 平行代理（同時跑多個 AI 代理）

## 定義

平行代理是讓多個 AI 代理同時處理不同任務（或同一任務的不同部分）的做法。[[claude-code|Claude Code]] 提供五種方式：子代理、agent view、代理團隊、dynamic workflows、projects，差別在誰協調、工作者要不要互相溝通、在本機還是雲端跑（[[src-claude-code-parallel-agents]]）。

## 重點

### 五種方式

- **[[subagents|子代理（Subagents）]]**：同一工作階段裡的委派工作者，在自己的 context 做支線任務、只回傳摘要。適合會把大量搜尋結果或 log 灌進主對話的任務（[[src-claude-code-parallel-agents]]）。
- **Agent view**：`claude agents` 打開的畫面，派出並監看背景工作階段，你只在需要時介入（[[src-claude-code-parallel-agents]]）。
- **代理團隊（Agent teams）**：一個 lead 帶多個成員，共用任務清單、互傳訊息；實驗性、預設關閉（[[src-claude-code-parallel-agents]]）。
- **Dynamic workflows**：腳本跑很多子代理並交叉檢查結果，適合大規模稽核、遷移或需要互相驗證的研究（[[src-claude-code-parallel-agents]]）。
- **Projects**：在 claude.ai/code 或桌面 App 的長期對話，Claude 開出 threads 在雲端平行跑，電腦關機也能繼續（[[src-claude-code-parallel-agents]]）。

### 怎麼選：三個問題

| 問題 | 選項 |
| --- | --- |
| 誰協調？ | Claude 在一個對話裡委派 → 子代理；你交出去再回來看 → agent view；Claude 規劃並監督一群人 → 代理團隊；腳本拿著計畫 → dynamic workflows |
| 工作者要不要溝通？ | 子代理只回報給開它的對話；agent view 只回報給你；自己開的工作階段可用跨工作階段訊息；代理團隊成員直接互傳 |
| 會不會改到同一批檔案？ | 用 [[git-worktree|worktree]] 隔離；代理團隊不隔離，要事先切分檔案 |

（[[src-claude-code-parallel-agents]]）

### 輔助工具

- **Worktree**：讓每個工作階段有自己的 checkout，避免互相覆蓋（[[src-claude-code-parallel-agents]]、[[src-what-is-git-worktree]]）。Claude Code 的 `--worktree` 和子代理的 `isolation: worktree` 都用它（[[src-claude-code-worktrees]]）。
- **跨工作階段訊息**：讓你自己開的工作階段互相傳遞發現與狀態（[[src-claude-code-parallel-agents]]）。
- **[[batch-command|`/batch`]]**：把一個大改動拆給 5 到 30 個各自在 worktree 的子代理（[[src-claude-code-parallel-agents]]）。流程是先列計畫給人核准，再平行實作，每個子代理跑完測試後各開一個 PR（[[src-claude-code-batch-command]]）。

### 代價

同時跑多個工作階段或子代理，token 用量會倍增（[[src-claude-code-parallel-agents]]）。

### 實例：Superpowers

[[superpowers|Superpowers]] 的流程是開 worktree（`using-git-worktrees`）後，派子代理逐任務實作並審查（`subagent-driven-development`）（[[src-superpowers-readme]]）。依官方分類，這屬於子代理＋worktree 的組合（推論）。

## 與其他概念的關係

- [[git-worktree]]：解決平行代理「改到同一批檔案」的問題，是輔助工具而不是一種平行方式（[[src-claude-code-parallel-agents]]）。
- [[pull-request]]：平行代理各自在分支上做完後，通常經 PR 合併回主分支（推論）。
- [[trust-pyramid|信任金字塔]]：平行代理讓產出量倍增，人工審查跟不上，更需要確定性檢查與驗證；dynamic workflows 的交叉檢查就是把驗證內建在平行流程裡（推論）。
- [[agent-skills|代理技能]]：`/batch` 本身就是一個技能，把平行模式包裝成可重複使用的流程（[[src-claude-code-parallel-agents]]）。

## 矛盾與未解問題

- 子代理的定位：官方把它的主要用途寫成「保護主對話的 context」，而 Superpowers 用它「逐任務實作」（[[src-claude-code-parallel-agents]]、[[src-superpowers-readme]]）。兩者不矛盾，但說明子代理的用途比總覽頁的一句話更廣（推論）。
- agent view、代理團隊、projects 都還在預覽或測試階段，行為可能改變（[[src-claude-code-parallel-agents]]）。

## 來源

- [[src-claude-code-parallel-agents]]
- [[src-claude-code-worktrees]]
- [[src-what-is-git-worktree]]
- [[src-superpowers-readme]]
- [[src-claude-code-batch-command]]
