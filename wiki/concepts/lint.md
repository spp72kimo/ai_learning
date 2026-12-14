---
title: Lint（靜態程式碼分析）
type: concept
tags: [程式開發, 靜態分析, lint]
sources: ["[[src-what-is-lint]]", "[[src-all-code-is-slop-talk]]", "[[src-what-is-pull-request]]", "[[src-agent-mistakes-into-checks]]", "[[src-tdd-vs-sdd]]", "[[src-poteto-comments-to-lint]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-14
updated: 2026-12-14
---

# Lint（靜態程式碼分析）

## 定義

lint 是一種**靜態程式碼分析（static code analysis）**工具：不必實際執行程式，就能掃描原始碼，標出可能的錯誤與違反規範的寫法，輸出警告或錯誤訊息（[[src-what-is-lint]]）。這個詞也常當動詞用，例如「跑一下 lint」。

## 重點

### 檢查什麼

- **錯誤**：語法錯誤、未宣告或未初始化的變數、未使用的變數、型別不符、空指標引用、死碼、寫錯的判斷條件（[[src-what-is-lint]]）。
- **規範**：命名慣例、縮排一致等風格問題，讓程式碼一致、好讀（[[src-what-is-lint]]）。

### 起源

1978 年由貝爾實驗室的 Stephen C. Johnson 為 C 語言開發，後來擴展到各種語言（[[src-what-is-lint]]）。名字取自織物上的線屑（lint），也就是「把小毛屑挑出來」的意象（[[src-what-is-lint]]）。

### 用法

- **規則可自訂**：依團隊規範停用某些檢查，或把警告升級成錯誤（[[src-what-is-lint]]）。
- **整合進建置流程**：在編譯或[[continuous-integration|持續整合（CI）]]時自動執行，及早發現問題（[[src-what-is-lint]]）。
- **不能取代人工審查**：lint 只是輔助，要和人工程式碼審查一起用（[[src-what-is-lint]]）。

### 常見工具

| 語言 | 工具 |
| --- | --- |
| JavaScript | ESLint |
| Python | Pylint（搭配 PEP 8） |
| CSS | Stylelint |
| Ruby | RuboCop |
| Java | Checkstyle、FindBugs |
| C++ | cpplint、clang-tidy |

（[[src-what-is-lint]]）

### 在 AI 代理時代的用法

[[lauren-tan|Lauren Tan]] 把 lint 當成約束 AI 代理的主要工具：agent 反覆犯同一個錯時，先寫 lint 規則擋住新的錯誤寫法，再回頭清掉既有範例，免得下一個 agent 照抄（[[src-agent-mistakes-into-checks]]）。她的團隊禁掉約 99% 的註解，改成 lint 規則，錯誤訊息直接叫 agent 修根本原因；也用目錄加 lint 禁止 Electron 主程序與渲染程序互相 import（[[src-agent-mistakes-into-checks]]）。給 agent 看的錯誤訊息不能只寫「禁止使用 setTimeout」，要寫出怎麼修，例如請 agent 檢查狀態依賴、改用事件回呼或生命週期 hook；agent 過不了檢查，就只能回頭修根本原因（[[src-poteto-comments-to-lint]]）。不過這個錯誤訊息範例不在演講逐字稿裡；她只說 lint 規則附上「好而且非常有幫助的錯誤訊息」，叫 agent 修根本原因而不是繞過去，並指出註解最大的問題是無法強制執行（[[src-all-code-is-slop-talk]]）。在她的[[trust-pyramid|信任金字塔]]裡，lint 屬於「確定性檢查」層，優先於寫成文字的規則（[[src-agent-mistakes-into-checks]]）。

她的技能外掛 [[pstack]] 把寫法說得更具體（[[src-pstack-skills-selected]]）：

- **錯誤訊息寫出修法**：lint 或 CI 的錯誤訊息要指出該改用哪個檔案、型別或函式。
- **棘輪式擋法**：某個寫法已經很普遍時，只在改動新增更多時才失敗，不要求一次清完。
- **先證明會失敗**：每個新檢查都要在一個真實的過去錯誤上失敗過；本機和 CI 跑同一個指令。
- **例外要留紀錄**：寫在違規的那一行，附理由、到期日和人的核准。

### 在本知識庫的應用

本知識庫把同一個概念套用在 wiki 上：`scripts/lint.py` 機械檢查 frontmatter、檔名、必要段落、斷掉的連結、孤兒頁、index 與 log 格式；需要判斷力的項目（頁面間矛盾、被推翻的舊主張）則交給 LLM。2026-12-14 起，`scripts/hooks/pre-commit` 會在每次 commit 前自動執行腳本，有 ERROR 就擋下，對應程式開發把 lint 整合進建置流程的做法（[[src-what-is-lint]]）。腳本另有一條引用檢查的 WARN 規則：內容段落沒有引用來源摘要頁、也沒標推論時發出警告。這是用機械規則篩出可疑處，再交給 LLM 判斷（推論）。這和「lint 要搭配人工審查」是同一種分工（推論）。完整流程見 [[wiki-operations]]，對照與缺口分析見 [[2026-12-14-lint-in-this-wiki]]。

## 與其他概念的關係

- [[tdd|測試驅動開發（TDD）]]：lint 不執行程式，測試要執行程式，兩者互補（推論）。本知識庫先前把 lint 比作 TDD 的事後檢驗（[[src-tdd-vs-sdd]] 頁的推論）；更精確的說法是，lint 檢查**形式**，測試檢查**行為**（推論）。
- [[sdd|規格驅動開發（SDD）]]：`CLAUDE.md` 是規格，`lint.py` 是依規格自動檢查的工具（推論）。
- [[wiki-operations]]：Ingest、Query、Lint 三種操作中的 Lint。
- [[trust-pyramid|信任金字塔]]：lint 是第二層「確定性檢查」的代表工具（[[src-agent-mistakes-into-checks]]）。
- [[pstack]]：`/correct` 和 `/no-prose` 兩個技能都把文字規則改寫成 lint（[[src-pstack-skills-selected]]）。
- [[pull-request|Pull Request（PR）]]：PR 常搭配 CI 自動跑靜態檢查，沒通過就不允許合併（[[src-what-is-pull-request]]）。本知識庫的 `pre-commit` hook 是同一種把關思路，只是時機在 commit 前（推論）。

## 矛盾與未解問題

- **起源說法不一致**：同一來源的兩則回覆說法不同。一則說是 Stephen C. Johnson 於 1978 年開發的獨立工具；另一則說它「起源於 Unix 的 C 語言編譯器錯誤處理機制中的一個模組」（兩者都見 [[src-what-is-lint]]）。兩則都沒附出處，待一手來源確認。
- [[src-what-is-lint]] 沒有談 lint 的缺點。[[src-agent-mistakes-into-checks]] 的作者補了一點：他的寫作檢查腳本標出的地方不一定是問題，也查不了事實；而且有 3 個他以為存在的檢查，其實在驗證錯的版本。誤報與規則雜訊仍待其他來源。

## 來源

- [[src-what-is-lint]]
- [[src-what-is-pull-request]]
- [[src-pstack-skills-selected]]
- [[src-all-code-is-slop-talk]]
- [[src-agent-mistakes-into-checks]]
- [[src-tdd-vs-sdd]]
- [[src-poteto-comments-to-lint]]
