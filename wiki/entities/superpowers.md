---
title: Superpowers
type: entity
tags: [工具, AI 代理, AI 輔助開發, 技能]
sources: ["[[src-superpowers-readme]]"]
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers

## 簡介

給 AI 程式代理用的開源技能框架和軟體開發方法論，由 Jesse Vincent 與 Prime Radiant 團隊開發，MIT 授權。網址：https://github.com/obra/superpowers（[[src-superpowers-readme]]）。

它由一組可組合的[[agent-skills|技能]]和一段啟動指令組成。代理在任何任務前都會檢查有沒有相關技能，技能自動觸發、而且是強制流程（[[src-superpowers-readme]]）。基本流程是：釐清需求（brainstorming）→ 寫計畫（writing-plans）→ 開獨立分支（using-git-worktrees）→ 子代理逐任務執行 → 強制 [[tdd|TDD]] → 程式碼審查 → 收尾合併（[[src-superpowers-readme]]）。

Claude Code 安裝方式：`/plugin install superpowers@claude-plugins-official`。另外支援 Codex、Cursor、Gemini CLI、GitHub Copilot CLI、OpenCode 等十多種代理工具（[[src-superpowers-readme]]）。

## 與本知識庫的關係

本知識庫中 [[tdd|TDD]] 與 [[sdd|SDD]] 在 AI 輔助開發上的實際應用案例：把「先規格、再計畫、測試先行」寫成代理必須遵守的技能。本知識庫的 `CLAUDE.md` 也是用文件規範 LLM 的行為，兩者做法相近。（推論）

## 相關頁面

- [[agent-skills]]、[[tdd]]、[[sdd]]

## 來源

- [[src-superpowers-readme]]
