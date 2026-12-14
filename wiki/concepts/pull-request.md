---
title: Pull Request（PR，拉取請求）
type: concept
tags: [程式開發, git, 版本控制, 協作, pull-request]
sources: ["[[src-what-is-pull-request]]", "[[src-all-code-is-slop-talk]]", "[[src-agent-mistakes-into-checks]]", "[[src-claude-code-batch-command]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Pull Request（PR，拉取請求）

## 定義

拉取請求（Pull Request，PR）是 GitHub、Bitbucket 等 Git 託管平台提供的協作機制。開發者用它申請把自己分支的程式碼變更，經過審查後合併（Merge）進目標分支，例如 `main`。它不是 Git 的本地指令（[[src-what-is-pull-request]]）。GitLab 把同一個功能叫合併請求（Merge Request，MR），概念完全相同（[[src-what-is-pull-request]]）。

## 重點

### 流程

1. 從主分支切出新分支；開源專案則先 Fork 到自己帳號下。
2. 在分支上 commit，再 push 到遠端。
3. 在平台上開 PR，說明改了什麼、為什麼改。
4. 隊友看差異（Diff）、留言討論，等自動化測試通過。
5. 有權限的人按下合併。

（[[src-what-is-pull-request]]）

### 為什麼要用 PR

PR 的本質是程式碼的「送簽審核」（[[src-what-is-pull-request]]）：

- **程式碼審查（Code Review）**：合併前由他人檢查邏輯、風格與潛在錯誤（[[src-what-is-pull-request]]）。
- **自動化把關**：搭配 [[continuous-integration|CI/CD]]，在開 PR 時自動跑單元測試或靜態檢查，沒通過就不允許合併（[[src-what-is-pull-request]]）。
- **權限與分支保護**：避免所有人都能直接推送到正式分支（[[src-what-is-pull-request]]）。
- **保留討論脈絡**：提交紀錄、討論與審查結果集中在 PR 頁面，方便日後追查（[[src-what-is-pull-request]]）。

### PR 與 MR 的命名差異

PR 的視角是「請目標專案**拉取**我的變更」，MR 的視角是「請目標專案**合併**我的分支」（[[src-what-is-pull-request]]）。

### AI 代理大量開 PR 時的審查

[[lauren-tan|Lauren Tan]] 自述演講前一個月送上正式環境約 3,000 個 PR，Grok Bot 全隊約 11,000 個，團隊 revert 率（合併後又撤回）約 0.5%。這個比率只算被撤回的 PR，後續 PR 修掉的 bug 不算在內（[[src-agent-mistakes-into-checks]]）。一手逐字稿另外提到：穩定版約每天發布一次，10 月約 227 人至少貢獻一個 PR，用戶端效能還比上線時更快（[[src-all-code-is-slop-talk]]）。

- **審查縮小成看驗證產物**：人不再逐行讀程式碼，而是看 agent 交出的影片、截圖、圖表和形式化驗證結果（[[src-all-code-is-slop-talk]]）。
- **自主合併有前提**：要等夠多修正已編碼成檢查和設計，剩下的審查面縮得夠小，agent 自己合併才可行（[[src-agent-mistakes-into-checks]]）。逐字稿的語氣比二手整理肯定：做得夠多次，「會發現沒什麼好審的了，可以讓 agent 自己合併大部分的 PR」（[[src-all-code-is-slop-talk]]）。
- **已在運作的自動合併**：每次發布後，Grok Bot 自動開一個 Cursor 專案，像真實使用者一樣對整個版本做模糊測試，發現 bug 就開修正 PR 並自動合併（[[src-all-code-is-slop-talk]]）。

這些數字都是講者自述，沒有第三方驗證；她說達到這個速度前，先花了約六個月調整環境（[[src-agent-mistakes-into-checks]]）。

### 和本知識庫的對照

本知識庫用 git 管理，但目前直接 commit 到 `main`，沒有走 PR。自動把關由 `scripts/hooks/pre-commit` 負責：每次 commit 前跑 `lint.py`，有 ERROR 就擋下（推論，依 `CLAUDE.md` 7.3 節）。這和「PR 沒通過 CI 就不能合併」是同一種把關思路，差別在時機：hook 在本機 commit 前檢查，PR 在合併前由平台檢查（推論）。

## 與其他概念的關係

- [[lint]]：PR 常搭配 CI 自動跑的「靜態檢查」就是 lint 一類工具。lint 也強調不能取代人工審查，而 PR 正是安排人工審查的地方（推論）。
- [[tdd|測試驅動開發（TDD）]]：TDD 寫出的測試，就是 PR 合併前 CI 自動跑的那些測試（推論）。
- [[continuous-integration|持續整合（CI）]]：PR 合併前的自動把關由 CI 執行（[[src-what-is-pull-request]]）。
- [[trust-pyramid|信任金字塔]]：金字塔上層的設計與檢查做得越好，PR 剩下要人審查的部分就越少（[[src-agent-mistakes-into-checks]]）。
- [[git-worktree]]：worktree 讓本地同時開多個分支平行工作，PR 負責把這些分支經審查合併回去（推論）。
- [[batch-command|/batch]]：Claude Code 的 `/batch` 讓每個子代理完成單元後自動開 PR，一次最多產生 30 個（[[src-claude-code-batch-command]]）。
- [[wiki-operations]]：本知識庫的 Lint 操作和 `pre-commit` hook，扮演的是 PR 把關的單人版本（推論）。

## 矛盾與未解問題

目前沒有。

## 來源

- [[src-what-is-pull-request]]
- [[src-all-code-is-slop-talk]]
- [[src-agent-mistakes-into-checks]]
- [[src-claude-code-batch-command]]
