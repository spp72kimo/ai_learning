---
title: "git 版控裡面，甚麼是 PR ?"
source: "https://www.perplexity.ai/session/9a59d027-0d26-4005-994e-c3310fe37b36"
author:
published:
created: 2026-12-14
description: "Perplexity is a free AI-powered answer engine that provides accurate, trusted, and real-time answers to any question."
tags:
  - "clippings"
---
claude code 裡面的 /batch 是甚麼？

在 Claude Code 中，`/batch <instruction>` 是一個內建的 **Skill** 命令，專門用來「平行處理跨越多個檔案或模組的大規模程式碼變更」 。它正好把你剛才問的 `git worktree` 與 PR 流程全部自動化串接起來 。code.claude+1

## 運作流程

當你輸入 `/batch` 並描述需求後，Claude Code 會照以下四個步驟執行：

- 研究與拆解：先掃描並研究整個程式碼庫，將這項大型任務拆分成 5 到 30 個彼此獨立的工作單元（Unit），並列出完整計畫給你審核 。code.claude+1

- 啟動多個背景 Subagent：等你批准計畫後，系統會為每個工作單元在背景各自生成一個 subagent 。[code.claude](https://code.claude.com/docs/zh-TW/commands)

- 用 Git Worktree 隔離開發：每個 subagent 都會分到一個獨立的 `git worktree` 與分支，讓多個 Agent 可以同時修改程式而不會互相蓋掉檔案 。code.claude+1

- 測試並自動開 PR：每個 subagent 完成自己負責的單元後，會自動跑測試並開啟對應的 PR（如果環境無法開 PR，則會直接回報執行結果） 。code.claude+1

## 適合的使用情境與範例

`/batch` 最適合「範圍廣、規則明確、可以拆成多個獨立區塊」的機械式重構或遷移任務，例如 ：code.claude+1

- 語言或框架遷移：`/batch migrate src/ from JavaScript to TypeScript`[code.claude](https://code.claude.com/docs/zh-TW/commands)

- 全面替換套件：`/batch replace all uses of lodash with native equivalents`[claudefa](https://claudefa.st/blog/guide/mechanics/simplify-batch-commands)

- 批次升級介面或補型別：`/batch migrate every handler to the v2 response helpers`[code.claude](https://code.claude.com/docs/en/best-practices)

## 使用前的注意事項

- 環境需求：預設需要在 Git 儲存庫內執行；若想在非 Git 專案中使用，需搭配 `WorktreeCreate` hook（且 Claude Code 需為 v2.1.281 以上版本） 。[code.claude](https://code.claude.com/docs/zh-TW/commands)

- 處理 `.env` 等忽略檔案：因為每個 worktree 都是乾淨的新檢出目錄，不會包含 `.gitignore` 裡的檔案；你可以在專案根目錄建立 `.worktreeinclude`，讓 Claude Code 建立每個 worktree 時自動複製需要的設定檔 。[code.claude](https://code.claude.com/docs/en/best-practices)

- Token 消耗較高：由於會同時平行啟動多個 subagent 各自保有獨立上下文，Token 成本會高於單一對話，因此建議留給真正需要大規模平行修改的任務 。[code.claude](https://code.claude.com/docs/en/best-practices)

![](https://www.google.com/s2/favicons?sz=128&domain=code.claude.com)

![](https://www.google.com/s2/favicons?sz=128&domain=macroscope.com)

![](https://www.google.com/s2/favicons?sz=128&domain=claudefa.st)