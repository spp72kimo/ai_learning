---
title: LLM Wiki 構想文件
type: source
source_type: note
author: 未知（使用者貼上的構想文件）
raw: raw/2026-12-12-llm-wiki-idea.md
tags: [知識管理, LLM, 個人知識庫]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# LLM Wiki 構想文件

## 一句話總結

與其讓 LLM 每次查詢都從原始文件重新檢索（RAG），不如讓 LLM 持續撰寫並維護一份結構化、互相連結的 markdown wiki，讓知識**累積複利**。

## 重點

1. **核心差異**：[[rag|RAG]] 每次提問都從零重新拼湊知識，沒有累積；[[llm-wiki|LLM Wiki]] 則是「編譯一次、持續更新」，交叉引用、矛盾標記、綜合論點都已經存在 wiki 裡。
2. **三層架構**：原始來源（不可修改）→ wiki（LLM 全權負責）→ schema（如 `CLAUDE.md`，規範 wiki 結構與流程，由人和 LLM 共同演進）。
3. **三種操作**：[[wiki-operations|Ingest、Query、Lint]]。一次 ingest 可能動到 10～15 個頁面；好的查詢答案應該存回 wiki。
4. **兩個導航檔**：[[index-and-log|index.md 與 log.md]]。index 是內容目錄，log 是只能往後追加的時間軸。在約 100 個來源、數百頁的規模下，只靠 index 就夠用，不需要向量資料庫。
5. **分工**：人負責挑來源、問好問題、思考意義；LLM 負責所有維護雜事。作者的做法是一邊開 LLM agent、一邊開 [[obsidian|Obsidian]] 即時瀏覽：「Obsidian 是 IDE，LLM 是程式設計師，wiki 是程式碼庫。」
6. **為何可行**：人類放棄 wiki 是因為維護成本成長得比價值快；LLM 不會厭倦、不會忘記更新交叉引用，讓維護成本趨近於零。
7. **思想淵源**：[[vannevar-bush|Vannevar Bush]] 1945 年提出的 [[memex|Memex]]。Bush 沒解決的問題是「誰來維護」，而 LLM 補上了這一塊。

## 值得注意的主張

- 「LLM 每次都在從零重新發現知識，沒有累積。」——這是對 RAG 的主要批評。
- index 檔在「約 100 個來源、數百頁」規模下效果出奇地好，可以省掉以 embedding 為基礎的 RAG 基礎設施。（作者經驗談，尚未有其他來源佐證）
- LLM 無法一次讀完含內嵌圖片的 markdown，解法是先讀文字，再分別查看圖片。

## 提到的工具

- [[obsidian|Obsidian]]：瀏覽 wiki 的介面，特別是 graph view
- [[obsidian-web-clipper|Obsidian Web Clipper]]：把網頁文章轉成 markdown
- [[dataview|Dataview]]：對 frontmatter 做查詢
- [[marp|Marp]]：用 markdown 做投影片
- [[qmd|qmd]]：本地 markdown 搜尋引擎（BM25＋向量＋LLM 重排序）
- 其他提及但未建頁：NotebookLM、ChatGPT 檔案上傳（作為 RAG 的例子）、matplotlib、Tolkien Gateway（粉絲 wiki 的例子）

## 適用情境

個人成長追蹤、長期研究、讀書伴讀 wiki、團隊內部 wiki、競品分析、旅行規劃、課程筆記、興趣深挖。

## 影響的頁面

- 新增：本頁、[[overview]]、[[llm-wiki]]、[[rag]]、[[memex]]、[[wiki-operations]]、[[index-and-log]]、[[obsidian]]、[[obsidian-web-clipper]]、[[dataview]]、[[marp]]、[[qmd]]、[[vannevar-bush]]
- 更新：[[index]]、[[log]]

## 疑問與後續

- 規模超過數百頁後，index 何時會不夠用？需要什麼門檻才導入 [[qmd]]？
- 「LLM 撰寫全部內容」可能放大 LLM 的錯誤或幻覺。要怎麼在 lint 中檢查「wiki 主張是否真的出自來源」？
- 可以找的來源：Vannevar Bush 原文〈As We May Think〉（1945）；RAG 的原始論文。
