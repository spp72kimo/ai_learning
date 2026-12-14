---
title: /batch 批次平行改動
type: concept
tags: [claude-code, AI 代理, 平行代理, git-worktree, pull-request]
sources: ["[[src-claude-code-batch-command]]", "[[src-claude-code-parallel-agents]]", "[[src-claude-code-worktrees]]"]
created: 2026-12-14
updated: 2026-12-14
---

# /batch 批次平行改動

## 定義

`/batch <instruction>` 是 [[claude-code|Claude Code]] 內建的技能：把一個大規模的程式碼改動拆成 5 到 30 個獨立單元，每個單元交給一個各自在 [[git-worktree|worktree]] 與分支裡的背景子代理平行處理，完成後自動跑測試並開 [[pull-request|PR]]（[[src-claude-code-batch-command]]）。官方把它歸為[[parallel-agents|平行代理]]的輔助工具，是子代理＋worktree 的包裝，不是另一種協調方式（[[src-claude-code-parallel-agents]]）。

## 重點

### 流程

1. **研究與拆解**：掃描程式碼庫，拆成 5 到 30 個彼此獨立的工作單元，列出計畫給使用者審核（[[src-claude-code-batch-command]]）。
2. **背景子代理**：核准後，每個單元生成一個背景子代理（[[src-claude-code-batch-command]]）。
3. **worktree 隔離**：每個子代理有自己的 worktree 與分支，不會互相覆蓋檔案（[[src-claude-code-batch-command]]）。
4. **測試與 PR**：各自跑測試後開 PR；無法開 PR 的環境改成回報結果（[[src-claude-code-batch-command]]）。

### 適用情境

範圍廣、規則明確、可拆成獨立區塊的機械式重構或遷移，例如 JavaScript 轉 TypeScript、把 lodash 換成原生寫法、把所有 handler 升級到 v2 回應格式（[[src-claude-code-batch-command]]）。

### 前提與代價

- 預設需要 Git 儲存庫；非 Git 專案要用 `WorktreeCreate` hook（[[src-claude-code-batch-command]]）。
- worktree 不含 gitignored 檔案，`.env` 等設定要靠 `.worktreeinclude` 複製（[[src-claude-code-batch-command]]、[[src-claude-code-worktrees]]）。
- 多個子代理各有獨立上下文，token 成本比單一對話高（[[src-claude-code-batch-command]]、[[src-claude-code-parallel-agents]]）。

## 與其他概念的關係

- [[parallel-agents|平行代理]]：`/batch` 是子代理＋worktree 的現成組合，省去自己拆任務、開 worktree 的步驟（[[src-claude-code-parallel-agents]]）。
- [[git-worktree]]：提供每個子代理的檔案隔離（[[src-claude-code-batch-command]]）。
- [[pull-request]]：每個單元完成後自動跑測試並開 PR（[[src-claude-code-batch-command]]）；之後由人或 [[continuous-integration|CI]] 把關再合併（推論，來源沒有提到 CI）。
- [[agent-skills|代理技能]]：`/batch` 本身就是一個技能（[[src-claude-code-parallel-agents]]）。
- [[sdd|規格驅動開發（SDD）]]：「先列計畫給人核准再動手」和 SDD 先寫規格的思路相同（推論）。
- [[trust-pyramid|信任金字塔]]：一次最多 30 個 PR，人工逐一審查負擔大，更依賴測試與確定性檢查（推論）。

## 矛盾與未解問題

- 單元之間若改到同一批檔案，合併 PR 時怎麼處理衝突？目前來源沒有說明。
- `WorktreeCreate` hook 需要「v2.1.281 以上」的說法只出現在 AI 回答，尚未查證（[[src-claude-code-batch-command]]）。

## 來源

- [[src-claude-code-batch-command]]
- [[src-claude-code-parallel-agents]]
- [[src-claude-code-worktrees]]
