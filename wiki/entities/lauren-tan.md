---
title: Lauren Tan
type: entity
tags: [人物, AI 輔助開發, AI 代理]
sources: ["[[src-all-code-is-slop-talk]]", "[[src-agent-mistakes-into-checks]]", "[[src-poteto-comments-to-lint]]", "[[src-poteto-fyi-sources]]", "[[src-trust-inverse-pyramid-post]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Lauren Tan

## 簡介

網路代號 poteto（[[src-poteto-comments-to-lint]] 的原始標題稱她為「X 上面的 Poteto」）。SpaceXSI 的首席工程師（Principal Engineer），也是 Grok Bot 團隊的核心成員。SpaceXSI 是 SpaceX 的 AI 部門，前身是 xAI；Grok Bot 是他們的 AI 隊友產品，桌面版是 Electron 應用程式（[[src-agent-mistakes-into-checks]]）。她曾是 Meta React 核心團隊成員，參與 React Compiler，2026 年初加入 [[cursor|Cursor]]（[[src-agent-mistakes-into-checks]]）。

**時間線不清楚**：原文同時寫她「2026 年初加入 Cursor」和「現在是 SpaceXSI 首席工程師」，沒交代兩者的先後關係（[[src-agent-mistakes-into-checks]]）。演講逐字稿也沒有說清楚：她自我介紹是在 SpaceXSI 做 Grok Bot，計時器和 Electron 的反例都說是「在 Cursor」看到的；Grok Bot 的 routines 又能啟動 Cursor 雲端 agent，發布後的模糊測試也是開一個 Cursor 專案（[[src-all-code-is-slop-talk]]）。兩家公司的關係仍待其他來源確認。她在 [[pstack]] 的 README 自述「在 Meta、Netflix 和 Cursor 處理過數百萬行程式碼」，並說 pstack 是她「每天在 Cursor」用來交付程式碼的技能（[[src-pstack-readme-guide]]）。README 的撰寫時間不明，無法用來判斷先後。

2026 年 11 月 11 日，她在 AI Engineer CODE 2026 主舞台發表演講〈All Code Is Slop (Except Mine)〉，提出[[trust-pyramid|信任金字塔]]：agent 犯錯時，修正優先放進程式碼庫設計與確定性檢查，最後才寫成文字規則（[[src-all-code-is-slop-talk]]）。她自述演講前一個月送上正式環境 3,000 個 PR，Grok Bot 團隊約 11,000 個，revert 率約 0.5%，並說這是先花六個月調整環境的結果（[[src-all-code-is-slop-talk]]）。演講中她也提到自己的外掛 pstack，裡面有把狀態機畫出來的 statechart 技能（[[src-all-code-is-slop-talk]]）。

這個框架更早出現在她 2026-10-16 的 X 貼文：四層是改程式碼庫、靜態分析、文字、人工審查，最底層是「最難擴大規模」的人工審查（[[src-trust-inverse-pyramid-post]]）。這則貼文本身就是寫給 agent 的提示詞，要讀者把它交給 agent，讓 agent 安裝 pstack、從過去的回饋和 commit 找出常見錯誤，再提出重構計畫（[[src-trust-inverse-pyramid-post]]）。

她的開源技能外掛 [[pstack]] 把這套想法做成工具：`/correct` 依架構、型別與 lint、測試、文件的順序修正 agent 反覆犯的錯，官方 Guide 也說人工審查不在修正清單上（[[src-pstack-readme-guide]]、[[src-pstack-skills-selected]]）。

她的作品不只這場演講：非官方整理網站 poteto.fyi 列出她在 X 上的 8 篇長文（例如〈The Complete Guide to pstack〉、〈Coding is Dead, Long Live Engineering〉）、10 場訪談與演講、39 則提示詞與教學貼文，以及她推薦的《葛洛夫給經理人的第一課》（[[src-poteto-fyi-sources]]）。完整的待研究清單見 [[src-poteto-fyi-sources]]。

## 與本知識庫的關係

她的主張和本知識庫的做法同一個方向：`CLAUDE.md` 是文字規則，`scripts/lint.py` 和 pre-commit hook 是確定性檢查（推論）。依她的金字塔，能寫成腳本檢查的規則，應該從 `CLAUDE.md` 搬進 `lint.py`（推論）。

## 相關頁面

- [[src-poteto-fyi-sources]]：作品待研究清單
- [[trust-pyramid]]
- [[pstack]]
- [[lint]]
- [[pull-request]]
- [[agent-skills]]

## 來源

- [[src-all-code-is-slop-talk]]（一手）
- [[src-agent-mistakes-into-checks]]
- [[src-poteto-comments-to-lint]]
- [[src-trust-inverse-pyramid-post]]（一手：X 貼文）
- [[src-pstack-readme-guide]]（一手：pstack README 與 Guide）
- [[src-pstack-skills-selected]]（一手：pstack 技能原文）
- [[src-poteto-fyi-sources]]（非官方索引）
