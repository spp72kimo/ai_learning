---
title: Cursor
type: entity
tags: [AI 輔助開發, 工具, AI 代理]
sources: ["[[src-tdd-vs-sdd]]", "[[src-superpowers-readme]]", "[[src-agent-mistakes-into-checks]]", "[[src-all-code-is-slop-talk]]", "[[src-poteto-fyi-sources]]", "[[src-trust-inverse-pyramid-post]]", "[[src-pstack-readme-guide]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Cursor

## 簡介

Cursor 是 AI 輔助開發工具，常和 [[claude-code|Claude Code]] 並列，被看作推動[[sdd|規格驅動開發（SDD）]]受到重視的工具之一（[[src-tdd-vs-sdd]]）。[[superpowers|Superpowers]] 也支援 Cursor（[[src-superpowers-readme]]）。

- **桌面版是 Electron 應用程式**：[[lauren-tan|Lauren Tan]] 演講裡的兩個反例都出自 Cursor（[[src-all-code-is-slop-talk]]）。
  - agent 把主執行緒的程式碼 import 進渲染執行緒，造成卡頓。
  - agent 用計時器修補 VS Code 命令式風格和 React 宣告式風格之間的架構衝突。由此推測 Cursor 的介面建立在 VS Code 之上（推論）。
- **雲端 agent 與專案**：Grok Bot 的 routines 可以啟動 Cursor 的雲端 agent。每次發布新版時，Grok Bot 會開一個 Cursor 專案，對整個版本做模糊測試，再自動開修正 PR（[[src-all-code-is-slop-talk]]）。
- **讓 agent 從頭做出瀏覽器的實驗**：成果超過 100 萬行程式碼。「一週」是最長的單次連續執行，整個研究約三週，也用了現成套件（[[src-agent-mistakes-into-checks]]）。
- **pstack 的 repo 在 cursor 組織底下**：Lauren Tan 的技能組 pstack 放在 `github.com/cursor/plugins`（[[src-poteto-fyi-sources]]）。她 2026-10-16 的貼文也直接叫讀者從這個網址安裝 pstack（[[src-trust-inverse-pyramid-post]]），可見當時 pstack 是以 Cursor 外掛的形式發布（推論）。pstack 的 README 說它是 Cursor 外掛，用 `/add-plugin pstack` 安裝（[[src-pstack-readme-guide]]）。
- **pstack 文件裡提到的 Cursor 功能**：外掛與技能、把技能變成跨回合常駐的 Custom Mode、`/loop` 喚醒機制、雲端子代理（各自有 VM 和分支）、Projects（一個協調者代理指揮雲端子代理）、Automations、Bugbot（[[src-pstack-readme-guide]]）。這些是 pstack 文件的描述，不是 Cursor 官方文件。

## 與本知識庫的關係

Cursor 是 [[lauren-tan|Lauren Tan]] 的[[trust-pyramid|信任金字塔]]裡主要反例的出處：agent 的錯誤寫法在這個程式碼庫裡擴散，促使她改用 lint 和架構約束（[[src-all-code-is-slop-talk]]）。她和 Cursor 的關係仍不清楚。有來源說她 2026 年初加入 Cursor（[[src-agent-mistakes-into-checks]]），但她在演講裡自稱在 SpaceXSI 做 Grok Bot（[[src-all-code-is-slop-talk]]）。

## 相關頁面

- [[lauren-tan]]、[[pstack]]、[[trust-pyramid]]、[[claude-code]]、[[superpowers]]、[[sdd]]

## 來源

- [[src-tdd-vs-sdd]]
- [[src-superpowers-readme]]
- [[src-agent-mistakes-into-checks]]
- [[src-all-code-is-slop-talk]]
- [[src-poteto-fyi-sources]]
- [[src-trust-inverse-pyramid-post]]
- [[src-pstack-readme-guide]]
