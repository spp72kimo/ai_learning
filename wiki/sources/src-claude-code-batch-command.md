---
title: Claude Code 的 /batch 是什麼（Perplexity 回答）
type: source
source_type: note
author: 未知（Perplexity 的 AI 生成回答，彙整 Claude Code 官方文件與網路文章）
raw: raw/2026-12-14-claude-code-batch-command.md
tags: [claude-code, AI 代理, 平行代理, git-worktree, pull-request]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# Claude Code 的 /batch 是什麼（Perplexity 回答）

> **可信度註記**：這是 Perplexity 的 AI 回答，不是原創文章。clipping 標題寫「git 版控裡面，甚麼是 PR ?」，但內容是使用者追問「claude code 裡面的 /batch 是甚麼？」的回答，應該是同一個 Perplexity 對話沿用了第一個問題的標題（[[src-what-is-git-worktree]] 也是同樣情況）。引用標記多半只剩網域（code.claude、claudefa.st），少數附完整網址（Claude Code 中文指令頁、best-practices 頁、claudefa.st 的文章）。

## 一句話總結

[[batch-command|`/batch <instruction>`]] 是 [[claude-code|Claude Code]] 內建的技能，把大規模、可拆分的程式碼改動拆成 5 到 30 個獨立單元，每個單元交給一個在自己 [[git-worktree|worktree]] 裡的背景子代理，完成後各自跑測試並開 [[pull-request|PR]]。

## 重點

1. **定位**：專門用來平行處理跨越多個檔案或模組的大規模程式碼變更；原文說它把 git worktree 與 PR 流程「全部自動化串接起來」。
2. **四個步驟**：
   - **研究與拆解**：掃描程式碼庫，把任務拆成 5 到 30 個彼此獨立的工作單元，列出完整計畫給使用者審核。
   - **啟動背景子代理**：使用者核准計畫後，每個單元各生成一個背景子代理。
   - **用 worktree 隔離**：每個子代理分到獨立的 `git worktree` 與分支，同時修改程式也不會互相覆蓋檔案。
   - **測試並自動開 PR**：每個子代理完成後自動跑測試並開對應的 PR；環境無法開 PR 時，改成直接回報執行結果。
3. **適合的任務**：範圍廣、規則明確、可以拆成多個獨立區塊的機械式重構或遷移。原文範例：
   - `/batch migrate src/ from JavaScript to TypeScript`
   - `/batch replace all uses of lodash with native equivalents`
   - `/batch migrate every handler to the v2 response helpers`
4. **使用前的注意事項**：
   - 預設要在 Git 儲存庫內執行；非 Git 專案要搭配 `WorktreeCreate` hook（原文說需 Claude Code v2.1.281 以上）。
   - 每個 worktree 是乾淨的新檢出，不含 `.gitignore` 裡的檔案；可在專案根目錄建 `.worktreeinclude`，讓建立 worktree 時自動複製 `.env` 等設定檔。
   - 多個子代理各自保有獨立上下文，token 成本高於單一對話，建議留給真正需要大規模平行修改的任務。

## 值得注意的主張

- 「先列計畫、核准後才動手」和 [[sdd|SDD]]、[[superpowers|Superpowers]] brainstorming 技能「設計核准前不准建造」是同一個思路，只是由工具內建（推論）。
- 「每個單元開一個 PR」代表人要審查的 PR 數量會跟著單元數增加（最多 30 個）。依[[trust-pyramid|信任金字塔]]的觀點，這類機械式改動更需要靠測試和檢查把關，而不是逐一人工審查（推論）。
- 「拆成彼此獨立的單元」是 `/batch` 能平行的前提；如果單元之間會改到同一批檔案，合併時仍可能衝突。來源沒有說明衝突怎麼處理（推論）。
- 「v2.1.281」這個版本號是 AI 回答引述的，尚未對照官方文件查證。
- `.worktreeinclude` 與 token 成本兩點，和官方文件的說法一致（[[src-claude-code-worktrees]]、[[src-claude-code-parallel-agents]]）。

## 影響的頁面

- 新增：本頁、[[batch-command]]
- 更新：[[parallel-agents]]（輔助工具中的 `/batch` 補上流程並連到新頁）、[[claude-code]]（簡介補連結）、[[pull-request]]（「與其他概念的關係」加上 `/batch`）、[[git-worktree]]（「與其他概念的關係」加上 `/batch`）、[[overview]]（來源數改為 18）、[[index]]、[[log]]

## 疑問與後續

- `WorktreeCreate` hook 的版本需求「v2.1.281」是否正確？可以查 Claude Code 官方的指令頁（commands）或 hooks 文件確認。
- 子代理各自開的 PR 若彼此衝突怎麼辦？`/batch` 有沒有合併順序或整合步驟？
- `/batch` 和 dynamic workflows 都會跑很多子代理，前者拆改動、後者有交叉檢查（[[src-claude-code-parallel-agents]]）。哪些任務該選哪一個？
