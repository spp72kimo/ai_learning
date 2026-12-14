---
title: Claude Code
type: entity
tags: [工具, AI 代理, AI 輔助開發, claude-code]
sources: ["[[src-claude-code-worktrees]]", "[[src-superpowers-announcement]]", "[[src-superpowers-readme]]", "[[src-superpowers-rave-review]]", "[[src-what-is-git-worktree]]", "[[src-claude-code-parallel-agents]]", "[[src-claude-code-batch-command]]", "[[src-pstack-readme-guide]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Claude Code

## 簡介

Claude Code 是 Anthropic 的 AI 程式代理工具，可以在終端機、桌面 App、VS Code 中使用（[[src-claude-code-worktrees]]）。它支援子代理（Subagents）、背景工作階段、hooks、外掛與技能（[[src-claude-code-worktrees]]）。

它內建 `--worktree`（`-w`）模式：在 `.claude/worktrees/<名稱>/` 開一個 [[git-worktree|git worktree]]，讓多個工作階段平行修改同一個 repo 而不互相覆蓋。互動式工作階段結束時，乾淨的 worktree 自動刪除，有變更的則詢問（[[src-claude-code-worktrees]]）。細節見 [[git-worktree]] 和 [[src-claude-code-worktrees]]。

要同時處理多件事，Claude Code 提供五種方式：子代理、agent view（`claude agents`）、代理團隊、dynamic workflows、projects；worktree、跨工作階段訊息和 `/batch` 是輔助工具（[[src-claude-code-parallel-agents]]）。比較與選法見 [[parallel-agents]]。其中 [[batch-command|`/batch`]] 會把大改動拆給多個 worktree 裡的子代理，各自跑測試並開 PR（[[src-claude-code-batch-command]]）。

[[superpowers|Superpowers]] 的契機是 2025-10-09 Anthropic 推出 Claude Code 外掛系統，可以用 `/plugin install` 安裝（[[src-superpowers-announcement]]、[[src-superpowers-readme]]）。第三方評測認為加了 Superpowers 後比原版 Claude Code 更有生產力（[[src-superpowers-rave-review]]）。

[[pstack]] 也能裝在 Claude Code：`/plugin marketplace add cursor/plugins` 再 `/plugin install pstack@cursor-plugins`，指令要加 `pstack:` 前綴。pstack 用 Cursor 的名詞寫成，另附一份對照文件，例如 Cursor 的 `Task` 對應 Claude Code 的 `Agent`，雲端 agent 對應 worktree；Cursor 專屬功能會略過並註明（[[src-pstack-readme-guide]]）。

## 與本知識庫的關係

本知識庫就是由 Claude Code 依 `CLAUDE.md` 維護的 [[llm-wiki|LLM Wiki]]，`pre-commit` hook 和 `lint.py` 也是在它的工作流程中執行（推論，依本 repo 的 `CLAUDE.md`）。它也是 [[superpowers|Superpowers]] 技能框架的主要宿主工具。

## 相關頁面

- [[git-worktree]]、[[parallel-agents]]、[[subagents]]、[[batch-command]]、[[superpowers]]、[[pstack]]、[[agent-skills]]、[[llm-wiki]]

## 來源

- [[src-claude-code-worktrees]]
- [[src-superpowers-announcement]]
- [[src-superpowers-readme]]
- [[src-pstack-readme-guide]]
- [[src-superpowers-rave-review]]
- [[src-what-is-git-worktree]]
- [[src-claude-code-parallel-agents]]
- [[src-claude-code-batch-command]]
