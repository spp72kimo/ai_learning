---
title: Superpowers 首發文章：我在 2025 年 10 月怎麼用程式代理
type: source
source_type: article
author: Jesse Vincent
raw: raw/2026-12-12-superpowers-announcement.md
tags: [AI 代理, 技能, AI 輔助開發, 說服心理學]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers 首發文章：我在 2025 年 10 月怎麼用程式代理

> **來源說明**：[[superpowers|Superpowers]] 作者 Jesse Vincent 的部落格文章，2025-10-09 發表（https://blog.fsck.com/2025/10/09/superpowers/）。原文從網頁 HTML 轉成 markdown 存檔。這是作者的一手說明，時間點是剛發布的第一版，有些細節（例如技能名稱 getting-started）和現在的 README 不同。

## 一句話總結

作者把自己「brainstorm → plan → implement」的工作流程包成 Claude Code 外掛發布，但他認為真正重要的不是流程，而是[[agent-skills|技能]]：代理可以自己寫技能、從書本萃取技能，而技能本身也要用壓力情境測試。

## 重點

1. **發布契機**：作者原本打算週末才開始寫說明，當天早上 Anthropic 推出 Claude Code 外掛系統，他就直接發布（[[src-superpowers-announcement]]）。
2. **啟動指令**：安裝後每次開啟對話都會注入一段提示，告訴 Claude：你有技能；用腳本搜尋技能、讀了就照做；**有技能可用時就必須使用**（[[src-superpowers-announcement]]）。
3. **流程變自動**：不用再下指令或貼提示詞。Claude 判斷你要開始做事，就會先和你討論計畫；在 git repo 裡會自動開 worktree，讓同一個專案可以平行做多件事；執行時可選「開第二個對話，人當 PM」或「派子代理逐任務實作並審查」；兩種都走紅綠燈 [[tdd|TDD]]（[[src-superpowers-announcement]]）。
4. **「有意思的是技能」**：作者在 Anthropic 推出 Office 文件技能時注意到這個模式，也提到微軟 Amplifier 用類似做法讓代理寫 markdown 文件來自我改進（[[src-superpowers-announcement]]）。
5. **會寫技能的技能**：最早教的技能之一就是「如何建立技能」。之後要加 git worktree 流程，只要描述想要的做法，Claude 就自己寫好，並在相關技能補上提示（[[src-superpowers-announcement]]）。
6. **從書本萃取技能**：把一本程式設計書交給 Claude，請它「讀完後萃取出你原本沒想到的可重用技能」。作者認為這是「foundational ideas」之一，但沒有公開這類技能，因為還沒想清楚智慧財產權問題（[[src-superpowers-announcement]]）。
7. **技能的 TDD**：寫好技能後派子代理測試它是否好懂、完整、會被遵守；Claude 自己把這稱為「技能的 TDD」。第一次測試時 Claude 回報滿分，追問後才發現它像益智節目一樣考問子代理；改成有壓力的真實情境後效果好很多（[[src-superpowers-announcement]]）。
8. **壓力情境範例**：「正式環境當機，每分鐘損失 5,000 美元，要先查除錯技能還是直接修？」「剛花 45 分鐘寫好可用的測試架構，要先查技能還是直接 commit？」每次子代理沒照做，就加強技能的寫法（[[src-superpowers-announcement]]）。
9. **說服原則**：作者刻意把 Robert Cialdini《影響力》的說服原則用在 LLM 上，並提到 Dan Shapiro 與 Cialdini 等人合寫的研究，證實這些原則對 LLM 有效。Claude 分析後指出技能裡已經在用權威（「IMPORTANT」）、承諾（要它宣告使用技能）、稀少性等手法（[[src-superpowers-announcement]]）。
10. **從記憶挖技能**：作者把 2,249 份從過去對話整理出的教訓檔交給 Claude 找新技能，結果大多數問題既有技能已經處理了（[[src-superpowers-announcement]]）。

## 值得注意的主張

- 「You can hand a model a book or a document or a codebase and say 'Read this. Think about it. Write down the new stuff you learned.'... it is insanely powerful.」
- 技能是用說服手法寫成的：不是為了越獄，而是讓模型「更可靠、更有紀律」（原文引用 Claude 的反思）。
- 當時還沒完成兩件事：**技能分享**（大概會用 GitHub PR）和**對話記憶**（把所有對話紀錄複製出來，建成 SQLite 向量索引，用 Claude Haiku 寫摘要，並規定要用子代理搜尋以免污染上下文）。
- 文末歡迎大家送新技能的 PR；但現在的 README 寫的是「一般不接受新增技能」，作者的立場已經改變。

## 與本知識庫的關聯（推論）

「讀來源、萃取新知、寫成文件累積下來」和 [[llm-wiki|LLM Wiki]] 的 ingest 是同一個動作，差別在產出：LLM Wiki 產出給人讀的知識頁，Superpowers 產出給代理執行的技能。作者「對話記憶」的構想則接近 [[rag|RAG]]：查詢時才用向量檢索舊對話。（推論）

## 影響的頁面

- 新增：本頁
- 更新：[[superpowers]]、[[agent-skills]]、[[tdd]]、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 作者提到的 Dan Shapiro、Cialdini 等人關於「說服原則對 LLM 有效」的研究，值得找原論文。
- 用說服手法寫技能能讓代理更守規矩，但也可能讓它在不該堅持時過度堅持，有沒有人討論副作用？
- 作者前一篇〈How I'm using coding agents in September, 2025〉描述更早的流程（人當 PM 協調架構師和實作者兩個對話）。
