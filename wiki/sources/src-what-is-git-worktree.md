---
title: git worktree 是什麼（Perplexity 回答）
type: source
source_type: note
author: 未知（Perplexity 的 AI 生成回答，彙整多篇網路文章）
raw: raw/2026-12-14-what-is-git-worktree.md
tags: [程式開發, git, 版本控制, git-worktree, AI 代理]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# git worktree 是什麼（Perplexity 回答）

> **可信度註記**：這是 Perplexity 的 AI 回答，不是原創文章。clipping 標題寫「git 版控裡面，甚麼是 PR ?」，但內容全是 `git worktree`，應該是同一個 Perplexity 對話沿用了第一個問題的標題。正文的引用標記大多只寫網域（git-scm、miniasp、ithelp.ithome、gitexplorer 等），只有少數附完整網址。內容分兩段：先是一般說明，再是使用者追問「請用清楚易懂的方式，讓我理解 git worktree」後的比喻版說明。

## 一句話總結

[[git-worktree|git worktree]] 是 Git 內建功能，讓同一個本地儲存庫同時開多個工作目錄（Working Tree），各自檢出不同分支、保有各自的修改，但共用同一份 `.git`，不必重新 `git clone`。

## 重點

1. **定義**：每個 worktree 是獨立資料夾，可以檢出不同分支，有各自的修改與暫存狀態；所有資料夾共用同一份 `.git` 版本資料。新資料夾裡的 `.git` 只是一個指向主儲存庫 `.git` 的檔案。
2. **比喻**：`.git` 是「檔案櫃」，工作資料夾是「辦公桌」。平常只有一張桌子，換任務就得把桌面收乾淨；worktree 是多搬幾張桌子出來，各攤開一個分支，大家共用同一個檔案櫃。
3. **取代 stash 的切換流程**：傳統做法是開發到一半先 `git stash` 或做半成品 commit，再切分支。用 worktree 時原資料夾完全不動，另開一個資料夾處理別的事，回來時未完成的修改都還在。
4. **三種使用情境**：
   - 緊急修復：開發新功能時另開目錄切到 `hotfix` 分支修 bug。
   - **平行執行多個 AI Agent**：每個 agent 在獨立資料夾與分支工作，避免檔案互相覆蓋；原文舉 Claude Code 的 `--worktree` 模式為例。
   - 本地審查與測試：把隊友的分支拉到獨立目錄做 Code Review 或跑耗時測試，同時在原目錄繼續寫。
5. **常用指令**：

| 指令 | 說明 |
| --- | --- |
| `git worktree add <路徑> <分支>` | 在指定路徑建立工作目錄，檢出既有分支 |
| `git worktree add -b <新分支> <路徑> <基準分支>` | 從基準分支開新分支，同時開出工作目錄 |
| `git worktree add --detach <路徑>` | 不綁定分支的臨時目錄，適合看舊版本或做實驗 |
| `git worktree list` | 列出所有工作目錄與對應分支 |
| `git worktree remove <路徑>` | 移除不再需要的工作目錄 |
| `git worktree prune` | 清理手動刪掉資料夾後殘留的紀錄 |

   範例：`git worktree add -b hotfix/login ../my-app-hotfix main`，會在上一層建立 `my-app-hotfix` 資料夾並切好新分支。

6. **注意事項**：
   - 同一個分支不能同時在兩個 worktree 檢出，Git 預設會阻止。
   - 所有 worktree 共用歷史與分支資訊，刪除分支等操作會反映到整個儲存庫；它不是獨立備份。
   - 未被 Git 追蹤的檔案（`.env`、`node_modules`、虛擬環境）不會複製過去，新 worktree 通常要重新安裝套件。
   - 在任何 worktree 裡 commit 或 push，都存回同一個檔案櫃，其他 worktree 馬上看得到。`git worktree remove` 只刪資料夾，分支和提交紀錄不會消失。

## 值得注意的主張

- 原文寫「Git 會規定每個 worktree 必須對應不同的分支」，但同一段也介紹了 `--detach`，可以不綁分支。所以更精確的說法是「同一個分支不能同時被兩個 worktree 檢出」（推論）。
- 「平行執行多個 AI Agent」是本來源和本知識庫最直接的交集。[[superpowers|Superpowers]] 的流程中有 `using-git-worktrees` 一步（[[src-superpowers-readme]]），首發文章也說它會在 git repo 裡自動開 worktree，讓同一專案平行做多件事（[[src-superpowers-announcement]]）。
- 「依賴各自獨立」的提醒對 AI agent 也適用：agent 在新 worktree 裡跑測試前，可能要先重裝套件或補 `.env`，否則測試會因環境缺失而失敗，而不是程式碼本身有錯（推論）。

## 影響的頁面

- 新增：本頁、[[git-worktree]]
- 更新：[[superpowers]]（流程中的 using-git-worktrees 連到新概念頁）、[[pull-request]]（「與其他概念的關係」加上 worktree）、[[overview]]（來源數改為 15、開發方法論主題補上 worktree）、[[index]]、[[log]]

## 疑問與後續

- Claude Code 的 `--worktree` 模式實際怎麼運作？worktree 建在哪、任務結束會不會自動清掉？（2026-12-14 已由官方文件回答，見 [[src-claude-code-worktrees]]。）
- 多個 agent 各在自己的 worktree 完成工作後，怎麼合併回主分支、衝突怎麼處理？這接到 [[pull-request|PR]] 的審查流程。
- 本知識庫的 `pre-commit` hook 是用 `core.hooksPath` 設定的；新 worktree 會不會共用這個設定？（推論：`core.hooksPath` 存在共用的 `.git/config`，應該會共用，但未驗證。）
