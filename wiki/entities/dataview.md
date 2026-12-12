---
title: Dataview
type: entity
tags: [工具, Obsidian 外掛]
sources: ["[[src-llm-wiki-idea]]"]
created: 2026-12-12
updated: 2026-12-12
---

# Dataview

## 簡介

[[obsidian|Obsidian]] 外掛，可以對頁面的 YAML frontmatter 下查詢，產生動態表格和清單（[[src-llm-wiki-idea]]）。

## 與本知識庫的關係

本知識庫每個頁面都有 frontmatter（`type`、`tags`、`sources`、`updated`），所以可以直接用。範例：列出所有概念頁與最後更新日期：

````
```dataview
TABLE title, updated FROM "wiki/concepts" SORT updated DESC
```
````

## 相關頁面

- [[obsidian]]

## 來源

- [[src-llm-wiki-idea]]
