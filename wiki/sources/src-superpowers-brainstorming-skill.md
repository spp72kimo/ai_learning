---
title: Superpowers 的 brainstorming 技能
type: source
source_type: other
author: Jesse Vincent 與 Prime Radiant
raw: raw/2026-12-12-superpowers-brainstorming-skill.md
tags: [需求釐清, 規格, 技能, AI 代理]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers 的 brainstorming 技能

> **來源說明**：[[superpowers|Superpowers]] 的 `skills/brainstorming/SKILL.md`，2026-12-12 從 GitHub main 分支下載原文。這是代理實際執行的規則，會隨版本更新。

## 一句話總結

規定代理在動手做任何東西之前，先弄清楚使用者「真正想要什麼、為什麼」：小事直接做，缺資訊才對話；提出幾種做法讓人選、寫設計文件、取得核准之後才能開始建造。

## 重點

1. **出發點**：代理很會做東西，但它對「使用者想要什麼」的理解「usually thinner than it feels」。懂了原因，才能把使用者沒提到的上百個決定做得像他們自己會做的一樣（[[src-superpowers-brainstorming-skill]]）。
2. **先判斷自己知道多少**：需求已經完整的小事就直接做；可以塞進一個檔案、缺的部分有明顯預設值的新東西，就直接做並說明用了哪些預設值；只有缺了重要資訊才開始對話（[[src-superpowers-brainstorming-skill]]）。
3. **適用範圍不只軟體**：觸發描述寫著任何創造性工作都要用，「in software or out of it (a talk, a business, a renovation)」（[[src-superpowers-brainstorming-skill]]）。
4. **先看再問**：在既有專案裡，先讀使用者指到的東西和相關程式碼，直到能解釋現況和改動會碰到什麼；不問專案已經回答的問題（[[src-superpowers-brainstorming-skill]]）。
5. **怎麼問**：只問「答案會改變做法」的問題，其他的自己決定並說明理由；一次問一個；用使用者的用語、不講流程術語；先用開放式問題讓對方描述，不要給選項，因為「Options steer」（[[src-superpowers-brainstorming-skill]]）。
6. **分段回放**：每理解一部分，就用 200～300 字描述回去讓使用者修正；使用者說的標為他們的，代理補的標為提案（[[src-superpowers-brainstorming-skill]]）。
7. **列出做法再寫文件**：提出 2～3 種實際可行的做法和取捨，推薦一個，讓使用者選（[[src-superpowers-brainstorming-skill]]）。
8. **依大小決定文件**：改動能整個貼出來就不用設計文件；小改動寫簡短版；專案寫完整設計文件，涵蓋意圖、目標、非目標、反目標（anti-goals，技術上能動但算失敗的情況）、限制、做法比較（[[src-superpowers-brainstorming-skill]]）。
9. **建造者檢查**：專案級的設計文件寫好後，派一個新的子代理扮演「拿到文件就要開工的人」來讀，把它的疑問分成三堆：已經有答案、小事自己決定、只有使用者能回答（[[src-superpowers-brainstorming-skill]]）。
10. **HARD-GATE**：設計被核准之前什麼都不能做，寫正式程式碼、建專案、裝套件都算；讀程式和探索可以。例外是使用者說不要問了，或同意做一個用完即丟的雛型（spike）。核准後只能接 writing-plans 技能（[[src-superpowers-brainstorming-skill]]）。

## 值得注意的主張

- 「Agentic work is waterfall, but very, very fast.」：代理開發本質上是瀑布式，但很快，所以先做個雛型試水溫常常是最便宜的學習方式。
- 「A default they never heard is one they couldn't reject.」：預設值一定要講出來，使用者才有機會拒絕。
- 使用者沒主動要求腦力激盪時，問完問題後要附上「如果由我決定，我會這樣設計……」，讓使用者可以直接全盤接受。
- 設計文件放在 `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`，只 commit 這一個路徑，避免把其他已暫存的東西一起送出。

## 與本知識庫的關聯（推論）

這份技能是 [[sdd|SDD]] 的具體做法：先框定目標、非目標、限制，再把設計寫成文件當契約，核准後才實作。「先看再問」「只問會改變做法的問題」也很像本知識庫 ingest 流程的「討論」步驟。它對小任務直接放行的規定，可能是在回應外界「小任務過度設計」的批評，但來源沒有說明理由。（推論）

## 影響的頁面

- 新增：本頁
- 更新：[[sdd]]、[[superpowers]]、[[agent-skills]]、[[index]]、[[log]]

## 疑問與後續

- 技能引用的 `builder-check-prompt.md` 和 `visual-companion.md` 沒有存檔。
- 「反目標（anti-goals）」這個概念值得另外找來源。
- 下一步的 writing-plans 技能還沒讀，計畫要寫到什麼程度？
