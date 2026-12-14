---
title: git worktree（多工作目錄）
type: concept
tags: [程式開發, git, 版本控制, git-worktree, AI 代理]
sources: ["[[src-what-is-git-worktree]]", "[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-claude-code-worktrees]]", "[[src-claude-code-parallel-agents]]", "[[src-claude-code-batch-command]]"]
created: 2026-12-14
updated: 2026-12-14
---

# git worktree（多工作目錄）

## 定義

`git worktree` 是 Git 內建功能，讓同一個本地儲存庫同時擁有多個工作目錄（Working Tree）。每個目錄檢出不同分支、有各自的修改與暫存狀態，但全部共用同一份 `.git` 版本資料，不必重新 `git clone`（[[src-what-is-git-worktree]]）。

比喻：`.git` 是檔案櫃，工作資料夾是辦公桌。worktree 是多搬幾張桌子出來，每張攤開一個分支，大家共用同一個檔案櫃（[[src-what-is-git-worktree]]）。

## 重點

### 運作方式

- 新 worktree 資料夾裡的 `.git` 不是完整儲存庫，只是指向主儲存庫 `.git` 的檔案，所以比 `git clone` 省空間又快（[[src-what-is-git-worktree]]）。
- 在任何 worktree 裡 commit 或 push，都寫回同一個儲存庫，其他 worktree 馬上看得到（[[src-what-is-git-worktree]]）。
- `git worktree remove` 只刪資料夾，分支和提交紀錄不會消失（[[src-what-is-git-worktree]]）。

### 和 stash 切分支的差別

傳統做法是開發到一半先 `git stash` 或做半成品 commit，再切分支處理別的事、切回來再取回。worktree 讓原資料夾完全不動，另開資料夾處理，不打斷原本的工作狀態（[[src-what-is-git-worktree]]）。

### 使用情境

- **緊急修復**：開發新功能時另開目錄切到 `hotfix` 分支修 bug（[[src-what-is-git-worktree]]）。
- **平行執行多個 AI agent**：每個 agent 在自己的資料夾與分支工作，避免檔案互相覆蓋（[[src-what-is-git-worktree]]）。[[superpowers|Superpowers]] 把它做成流程中的一步（`using-git-worktrees`），在 git repo 裡自動開 worktree，讓同一專案平行做多件事（[[src-superpowers-readme]]、[[src-superpowers-announcement]]）。
- **本地審查與測試**：把隊友的分支拉到獨立目錄做 Code Review 或跑長時間測試（[[src-what-is-git-worktree]]）。

### 常用指令

| 指令 | 說明 |
| --- | --- |
| `git worktree add <路徑> <分支>` | 建立工作目錄，檢出既有分支 |
| `git worktree add -b <新分支> <路徑> <基準分支>` | 開新分支並同時開出工作目錄 |
| `git worktree add --detach <路徑>` | 不綁分支的臨時目錄 |
| `git worktree list` | 列出所有工作目錄 |
| `git worktree remove <路徑>` | 移除工作目錄 |
| `git worktree prune` | 清理手動刪資料夾後的殘留紀錄 |

（[[src-what-is-git-worktree]]）

### 注意事項

- 同一個分支不能同時在兩個 worktree 檢出（[[src-what-is-git-worktree]]）。
- 它不是備份：刪除分支等操作會反映到整個儲存庫（[[src-what-is-git-worktree]]）。
- 未追蹤的檔案（`.env`、`node_modules`、虛擬環境）不會複製過去，新 worktree 通常要重新安裝套件（[[src-what-is-git-worktree]]）。[[claude-code|Claude Code]] 用 `.worktreeinclude` 解決 gitignored 檔案的部分，但這類檔案在工作階段結束、worktree 被刪時也會一起消失（[[src-claude-code-worktrees]]）。

### Claude Code 的 `--worktree` 模式

- **建立**：`claude --worktree <名稱>`（或 `-w`）在 repo 根目錄的 `.claude/worktrees/<名稱>/` 建 worktree，新分支叫 `worktree-<名稱>`；不給名稱就自動產生。官方建議把 `.claude/worktrees/` 加進 `.gitignore`（[[src-claude-code-worktrees]]）。
- **基準分支**：預設從遠端預設分支開（`worktree.baseRef: "fresh"`），可改成 `"head"` 從目前本地 `HEAD` 開；`--worktree "#1234"` 可直接從某個 PR 開（[[src-claude-code-worktrees]]）。
- **結束時的清理**：互動式工作階段離開時，乾淨且未命名的 worktree 連同分支自動刪除；有變更、命名過或狀態無法確認時會詢問。`-p` 非互動模式不清理。子代理與背景工作階段的 worktree 由定期 sweep 在超過 `cleanupPeriodDays` 後移除，仍有未提交或未推送工作時保留（[[src-claude-code-worktrees]]）。
- **隔離**：Claude Code 擋下寫到主 checkout 的檔案編輯、工作目錄在主 checkout 的指令和看得出來的 git 重新導向；但 `cp`、shell 重新導向、腳本裡算出的路徑仍繞得過（[[src-claude-code-worktrees]]）。
- **子代理**：在自訂子代理的 frontmatter 加 `isolation: worktree`，每個子代理各開一個 worktree（[[src-claude-code-worktrees]]）。

## 與其他概念的關係

- [[parallel-agents|平行代理]]：官方把 worktree 定位為平行代理的輔助工具，負責檔案隔離；代理團隊不使用 worktree，要事先切分檔案（[[src-claude-code-parallel-agents]]）。
- [[pull-request|Pull Request]]：worktree 解決「本地同時開多個分支」，PR 解決「分支怎麼經審查合併回去」。多個 agent 各在自己的 worktree 做完後，通常各開一個 PR 合併（推論）。
- [[trust-pyramid|信任金字塔]]：agent 平行跑在不同 worktree，產出量變大，更需要確定性檢查與驗證把關，而不是靠人逐一審查（推論）。
- [[batch-command|/batch]]：Claude Code 的 `/batch` 替每個子代理開一個 worktree 與分支，讓多個單元同時修改而不互相覆蓋（[[src-claude-code-batch-command]]）。
- [[agent-skills|代理技能]]：Superpowers 的 `using-git-worktrees` 是把 worktree 操作包成技能的例子（[[src-superpowers-readme]]）。

## 矛盾與未解問題

- 來源說「每個 worktree 必須對應不同的分支」，但同一來源也介紹了不綁分支的 `--detach`。較精確的說法是「同一分支不能同時被兩個 worktree 檢出」（推論，[[src-what-is-git-worktree]]）。
- 新 worktree 是否共用 `core.hooksPath` 這類 repo 設定（例如本知識庫的 `pre-commit` hook）？官方文件只說 `.git` 目錄共用（[[src-claude-code-worktrees]]），沒有直接談 git hooks，仍未實測。

## 來源

- [[src-what-is-git-worktree]]
- [[src-superpowers-readme]]
- [[src-superpowers-announcement]]
- [[src-claude-code-worktrees]]
- [[src-claude-code-parallel-agents]]
- [[src-claude-code-batch-command]]
