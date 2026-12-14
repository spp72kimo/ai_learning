---
title: pstack
type: entity
tags: [AI 代理, AI 輔助開發, 代理技能, 工具]
sources: ["[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]", "[[src-trust-inverse-pyramid-post]]", "[[src-all-code-is-slop-talk]]", "[[src-poteto-fyi-sources]]", "[[src-superpowers-readme]]", "[[src-superpowers-announcement]]"]
created: 2026-12-14
updated: 2026-12-14
---

# pstack

## 簡介

[[lauren-tan|Lauren Tan]] 開源的代理技能外掛，MIT 授權，放在 `github.com/cursor/plugins` 的 `pstack/` 資料夾。2026-12-13 的版本是 0.15.51，標語是「想走得快，先走得深」（[[src-pstack-readme-guide]]）。主要給 [[cursor|Cursor]] 使用，也能裝在 [[claude-code|Claude Code]]，靠一份對照文件把 Cursor 的名詞轉成 Claude Code 的（[[src-pstack-readme-guide]]）。

內容包含 60 個技能，其中 24 個是單一原則的短技能；入口技能 `/poteto-mode` 底下有 22 本 playbook。另外有兩個子代理：執行委派工作的 poteto-agent，以及專門砍註解的 Comment Sicko。還附了一套預設不啟用的自動化包 benny，負責分流 Slack 的問題回報並修 bug（[[src-pstack-readme-guide]]）。

- **設計重點**：一個入口自動分派、以驗證為核心、刻意不提供規劃技能。README 說「最好的規格就是程式碼」（[[src-pstack-readme-guide]]）。
- **把[[trust-pyramid|信任金字塔]]做成工具**：`/correct` 依「架構 → 型別與 lint → 測試 → 文件」修正 agent 反覆犯的錯，`/no-prose` 把能強制執行的文字規則改寫成檢查，`/create-verification-skill` 讓 agent 能自己驗證成果（[[src-pstack-skills-selected]]）。
- **手動呼叫**：讀過的 11 個技能都設成 `disable-model-invocation: true`，模型不會自己觸發，要使用者輸入斜線指令（[[src-pstack-skills-selected]]）。這和 [[superpowers|Superpowers]] 自動觸發的設計不同（[[src-superpowers-readme]]）。
- **多模型**：審查與設計小組預設同時用 Fable 5.2、Opus 5.5、Gemini 4 Neon，評審刻意找不同廠商的模型（[[src-pstack-readme-guide]]）。
- **發布方式**：2026-10-16 的貼文要讀者把貼文交給 agent，由 agent 安裝 pstack，並用 `/correct`、`/architect` 找出常見錯誤、提出重構計畫（[[src-trust-inverse-pyramid-post]]）。演講裡她提到 pstack 裡有畫狀態機的 statechart 技能（[[src-all-code-is-slop-talk]]）。

## 與本知識庫的關係

pstack 是信任金字塔的實作範例，也是和 Superpowers 對照的第二個技能框架（推論）。兩者都把工作方法寫成技能，但 Superpowers 偏向把流程寫成強制的文字規則，pstack 偏向把規則從文字搬到檢查（[[src-superpowers-announcement]]、[[src-pstack-skills-selected]]）。它的 `/correct` 規則表和 `/no-prose` 盤點法，可以拿來檢視本知識庫的 `CLAUDE.md` 和 `lint.py` 分工（推論）。

## 相關頁面

- [[lauren-tan]]、[[trust-pyramid]]、[[superpowers]]、[[agent-skills]]、[[cursor]]、[[claude-code]]、[[lint]]、[[formal-verification]]
- 來源摘要：[[src-pstack-readme-guide]]、[[src-pstack-skills-selected]]

## 來源

- [[src-pstack-readme-guide]]（一手：README 與 Guide）
- [[src-pstack-skills-selected]]（一手：技能原文）
- [[src-trust-inverse-pyramid-post]]
- [[src-all-code-is-slop-talk]]
- [[src-poteto-fyi-sources]]（非官方索引）
- [[src-superpowers-readme]]、[[src-superpowers-announcement]]（對照用）
