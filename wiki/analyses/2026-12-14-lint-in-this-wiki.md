---
title: 本知識庫如何應用 lint
type: analysis
tags: [lint, 知識管理, 工作流程]
sources: ["[[src-what-is-lint]]", "[[src-llm-wiki-idea]]", "[[src-agent-mistakes-into-checks]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 本知識庫如何應用 lint

## 問題

我們的 wiki 這個知識庫有應用 [[lint]] 嗎？如果有，和程式開發的 lint 對照起來是什麼樣子，又還缺什麼？

## 結論

有，而且分兩層，正好是程式 lint「機械檢查＋人工審查」的分工（[[src-what-is-lint]]）：

1. **第一層 `scripts/lint.py`**：機械檢查形式，例如連結、frontmatter、檔名、index、log、`raw/` 是否被改。
2. **第二層 LLM 審查**：`CLAUDE.md` 7.3 規定，跑完腳本後，由 LLM 檢查矛盾、過時主張、缺頁的概念與資料缺口（[[wiki-operations]]、[[src-llm-wiki-idea]]）。

提問當時和一般程式專案相比還缺三件事：沒有自動觸發、不檢查內容是否忠於來源、完整的第二層健康檢查還沒正式跑過（推論）。後續已補上：pre-commit hook 提供自動觸發、引用檢查 WARN 篩出整段沒引用的地方、2026-12-14 也跑了第一次完整 lint。剩下「主張是否真的出自來源」仍只能靠 LLM 判斷（推論，依 2026-12-14 的 repo 狀態）。

## 推論過程

### 第一層：`lint.py` 對照程式 lint 的兩類檢查

程式 lint 不執行程式、只靜態掃描原始碼，檢查「錯誤」與「規範」兩類問題，規則可自訂，也可以分級成警告與錯誤（[[src-what-is-lint]]）。`lint.py` 不理解頁面內容，只比對形式，是同一種靜態檢查（推論）。

| 程式 lint（[[src-what-is-lint]]） | `lint.py` 實際檢查的項目 |
| --- | --- |
| **錯誤**：未宣告的變數、型別不符 | 斷掉的 wikilink、孤兒頁、frontmatter 缺欄位、`type` 和資料夾對不上、`raw:` 指向不存在的檔案、index 漏列或多列、頁面總數不符 |
| **規範**：命名、縮排 | 檔名要用 kebab-case、`src-` 前綴、日期格式、必要段落、log 標題格式 |
| 依專案自訂規則 | `raw/` 不可修改（比對 git 歷史）、log 只能追加、過去月份的紀錄檔不可修改 |
| 警告與錯誤分級 | 分 ERROR 和 WARN。WARN 有「index 沒依字母排序」與「內容段落沒有引用」兩種，有 ERROR 時結束碼是 1 |

（右欄依 2026-12-14 的 `scripts/lint.py` 原始碼整理）

### 第二層：對應「要搭配人工審查」

來源強調 lint 只是輔助工具，要和人工程式碼審查結合（[[src-what-is-lint]]）。本知識庫的 Lint 操作原本就包含需要判斷的項目：頁面間的矛盾、被推翻的舊主張、缺頁的概念、可補齊的資料缺口（[[src-llm-wiki-idea]]）。`CLAUDE.md` 把這些交給 LLM，在腳本之後執行（[[wiki-operations]]）。

### 和程式專案相比的缺口（推論）

1. **沒有自動觸發**：repo 裡沒有 git pre-commit hook，也沒有 CI。lint 只在 ingest 第 9 步和使用者說「lint」時執行，而且要靠 LLM 記得去跑。程式專案通常把 lint 整合進建置流程（[[src-what-is-lint]]）。
2. **不檢查內容是否忠於來源**：腳本抓得到「連結斷了」，抓不到「這句主張沒標來源」或「來源裡根本沒有這句話」。這是 [[src-llm-wiki-idea]] 留下的開放問題。
3. **完整的第二層還沒跑過**：提問當時，log 裡沒有任何一筆 `lint` 類型的紀錄。**已於 2026-12-14 跑過**，之後 log 已有多筆 `lint` 紀錄。

### 可能的改進（推論）

- **補第 1 點**：加一個 git pre-commit hook，commit 前自動跑 `lint.py`，有 ERROR 就擋下來。**已於 2026-12-14 實施**：`scripts/hooks/pre-commit`，以 `core.hooksPath` 啟用；同時修正腳本把行內程式碼裡的 `[[...]]` 誤判成連結的問題。
- **補第 2 點**：在腳本加一條 WARN 規則，抓出「概念頁的段落裡完全沒有引用任何來源摘要頁」的情況。雖然仍是機械檢查，但可以篩出最可疑的地方，再交給 LLM 判斷。**已於 2026-12-14 實施**，範圍擴大到概念、實體、分析頁的每個內容段落；標明「推論」的段落也算通過。首次執行抓到 1 處：[[obsidian]] 的「簡介」。

這兩項都會改到流程或 schema，依 `CLAUDE.md` 第 12 節要經使用者同意。

### 從信任金字塔看（2026-12-14 補充）

[[lauren-tan|Lauren Tan]] 的[[trust-pyramid|信任金字塔]]主張：agent 重複犯錯時，修正優先放進設計與確定性檢查，最後才寫成文字規則（[[src-agent-mistakes-into-checks]]）。照這個角度，本知識庫的 `CLAUDE.md` 是文字規則層，`lint.py` 是確定性檢查層，上面兩項改進都是把規則從文字層往上搬（推論）。文章作者把 74 則修正筆記分成「可刪、可改寫成檢查、只能留文字」三類（[[src-agent-mistakes-into-checks]]）。下一步可以用同樣方法清點 `CLAUDE.md` 的規則（推論）。作者也發現有些檢查在驗證錯的版本，所以 `lint.py` 本身也值得定期回頭檢查（推論）。

[[pstack]] 提供了兩個可以直接套用的清點方法（[[src-pstack-skills-selected]]）：`/correct` 在 agent 指示檔裡維護一張規則表，每條規則配上強制它的東西，沒有強制機制的規則一眼就看得出來；`/no-prose` 把每條規則分成「重述程式碼」「可機械強制」「需要判斷」三類，可強制的改寫成檢查後，就把原本的文字刪掉。套在本知識庫，就是逐條標出 `CLAUDE.md` 的規則由 `lint.py`、pre-commit hook 還是只靠文字執行（推論）。

## 來源

- [[src-what-is-lint]]
- [[src-llm-wiki-idea]]
- [[src-agent-mistakes-into-checks]]
- [[src-pstack-skills-selected]]
