---
title: 紀錄
type: overview
created: 2026-12-12
---

# 紀錄

> 只能往後追加。查最近 5 筆：`grep "^## \[" wiki/log.md | tail -5`

## [2026-12-12] init | 建立知識庫架構

- 新增：`CLAUDE.md`（schema）、`README.md`、`raw/`、`wiki/` 目錄結構、[[index]]、[[log]]
- 備註：依「LLM Wiki」構想建立；wiki 以繁體中文撰寫，檔名採小寫英文 kebab-case。

## [2026-12-12] ingest | LLM Wiki 構想文件

- 原始檔：`raw/2026-12-12-llm-wiki-idea.md`
- 新增：[[src-llm-wiki-idea]]、[[overview]]、[[llm-wiki]]、[[rag]]、[[memex]]、[[wiki-operations]]、[[index-and-log]]、[[obsidian]]、[[obsidian-web-clipper]]、[[dataview]]、[[marp]]、[[qmd]]、[[vannevar-bush]]
- 更新：[[index]]
- 備註：第一個示範 ingest；使用者要求直接示範，因此略過「先討論重點」步驟。

## [2026-12-12] schema | 新增 Clippings/ 收件匣

- 更新：`CLAUDE.md` 第 2、3、4、7.1、11 節
- 備註：使用者的 Obsidian Web Clipper 存檔位置是 `Clippings/`。改為把 `Clippings/` 當作收件匣，ingest 時用 `git mv` 原封不動移進 `raw/` 並依規範改名。

## [2026-12-12] schema | 對話回覆一律使用繁體中文

- 更新：`CLAUDE.md` 第 10 節
- 備註：使用者要求以後的對話回覆都用繁體中文，並同意寫進 schema。

## [2026-12-12] ingest | 甚麼是 TDD 和 SDD？

- 原始檔：`raw/2026-12-12-tdd-vs-sdd.md`（從 `Clippings/甚麼是TDD 和 SDD.md` 原封不動移入；該檔原本未納入 git，因此用一般 mv 而非 git mv）
- 新增：[[src-tdd-vs-sdd]]、[[tdd]]、[[sdd]]、[[bdd]]（待補頁面）
- 更新：[[llm-wiki]]、[[overview]]、[[index]]
- 備註：來源是 Perplexity 的 AI 回答，屬二手彙整，已在摘要頁標註可信度。使用者要求直接做，略過討論步驟。

## [2026-12-12] schema | 新增 lint 自動檢查腳本

- 新增：`scripts/lint.py`
- 更新：`CLAUDE.md` 第 3 節（目錄結構）、7.1 節（ingest 新增「自動檢查」步驟，後續步驟重新編號）、7.3 節（lint 先跑腳本）；`README.md`
- 備註：仿照 TDD，把 schema 裡可機械判斷的規則寫成自動檢查；已在測試副本故意製造錯誤，確認都會被抓到。第一次執行找到 5 個既有問題：[[index-and-log]]、[[llm-wiki]]、[[memex]]、[[rag]]、[[wiki-operations]] 缺少「## 來源」段落，尚未修正，待使用者同意。

## [2026-12-12] lint | 補上概念頁缺少的「來源」段落

- 更新：[[index-and-log]]、[[llm-wiki]]、[[memex]]、[[rag]]、[[wiki-operations]]
- 備註：`scripts/lint.py` 第一次執行時發現這 5 頁缺少 `CLAUDE.md` 規定的「## 來源」段落。依各頁 frontmatter 的 `sources` 補上，內容沒有其他改動。補完後 lint 全部通過。

## [2026-12-12] ingest | Superpowers README

- 原始檔：`raw/2026-12-12-superpowers-readme.md`（從 GitHub `obra/superpowers` main 分支下載的 README 原文）
- 新增：[[src-superpowers-readme]]、[[superpowers]]、[[agent-skills]]
- 更新：[[tdd]]、[[sdd]]、[[overview]]、[[index]]
- 備註：使用者先問了專案內容，再要求存檔並 ingest，因此略過討論步驟。README 是作者自述，效果宣稱未附數據，已在摘要頁標註。
