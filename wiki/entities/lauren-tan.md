---
title: Lauren Tan
type: entity
tags: [人物, AI 輔助開發, AI 代理]
sources: ["[[src-agent-mistakes-into-checks]]", "[[src-poteto-comments-to-lint]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Lauren Tan

## 簡介

網路代號 poteto（[[src-poteto-comments-to-lint]] 的原始標題稱她為「X 上面的 Poteto」）。SpaceXSI 的首席工程師（Principal Engineer），也是 Grok Bot 團隊的核心成員。SpaceXSI 是 SpaceX 的 AI 部門，前身是 xAI；Grok Bot 是他們的 AI 隊友產品，桌面版是 Electron 應用程式（[[src-agent-mistakes-into-checks]]）。她曾是 Meta React 核心團隊成員，參與 React Compiler，2026 年初加入 Cursor（[[src-agent-mistakes-into-checks]]）。

**時間線不清楚**：原文同時寫她「2026 年初加入 Cursor」和「現在是 SpaceXSI 首席工程師」，沒交代兩者的先後關係；演講裡多數問題出自她在 Cursor 的經驗，解法則做在 Grok Bot 團隊的內部框架 Dune 裡（[[src-agent-mistakes-into-checks]]）。可看演講影片或官方逐字稿確認。

2026 年 11 月 11 日，她在舊金山 AI Engineer Code Summit 主舞台發表演講〈All Code Is Slop (Except Mine)〉，提出[[trust-pyramid|信任金字塔]]：agent 犯錯時，修正優先放進程式碼庫設計與確定性檢查，最後才寫成文字規則（[[src-agent-mistakes-into-checks]]）。她自述演講前一個月送上正式環境約 3,000 個 PR，團隊 revert 率約 0.5%，並說這是先花約六個月調整環境的結果（[[src-agent-mistakes-into-checks]]）。

## 與本知識庫的關係

她的主張和本知識庫的做法同一個方向：`CLAUDE.md` 是文字規則，`scripts/lint.py` 和 pre-commit hook 是確定性檢查（推論）。依她的金字塔，能寫成腳本檢查的規則，應該從 `CLAUDE.md` 搬進 `lint.py`（推論）。

## 相關頁面

- [[trust-pyramid]]
- [[lint]]
- [[pull-request]]
- [[agent-skills]]

## 來源

- [[src-agent-mistakes-into-checks]]
- [[src-poteto-comments-to-lint]]
