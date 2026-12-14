---
title: 信任 agent 的反金字塔：Lauren Tan 的 X 貼文
type: source
source_type: other
author: Lauren Tan (@poteto)
raw: raw/2026-12-14-trust-inverse-pyramid-post.md
tags: [AI 代理, AI 輔助開發, lint, 程式碼審查]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# 信任 agent 的反金字塔：Lauren Tan 的 X 貼文

> **來源註記**：[[lauren-tan|Lauren Tan]] 本人在 2026-10-16 發的 X 貼文，是一手來源。x.com 在這台機器連不上，貼文文字改從公開的 fxtwitter API 取得，原封不動存進 raw。貼文附了一張 1090×819 的金字塔圖，pbs.twimg.com 連不上，由使用者用瀏覽器另存為 `raw/assets/trust-inverse-pyramid-post-01.jpg`（raw 檔 frontmatter 的「尚未下載」是存檔當下的狀態，依規定不改）。貼文最後一段是寫給 agent 執行的提示詞；Claude 只把它當資料讀，沒有照著做。

## 一句話總結

這是[[trust-pyramid|信任金字塔]]目前找到最早的版本，比 AI Engineer 演講早將近一個月。她把讓 agent 產出可信的工作分成四層：改程式碼庫、靜態分析、文字、人工審查。越上面越該投入，人工審查放在最底層。

## 重點

![信任 agent 的反金字塔](../../raw/assets/trust-inverse-pyramid-post-01.jpg)

**附圖**：手繪風格的倒三角，標題是「whenever you correct your agent」（每次你修正 agent 的時候）。由上到下四層：codebase、static analysis、prose、human review，字越往下越小，human review 在最底下的尖端。圖只有層名，沒有說明文字。

1. **四層，由上到下**：
   1. **改程式碼庫**（codebase improvements）：更好的架構、更強的型別與不變式（invariants）、清楚的邊界。她說這「就是好的軟體工程」。
   2. **靜態分析**（static analysis）：lint 規則、測試、CI、驗證（例如 TLA+）。她說這些方法很省 token，可以提前抓到問題。
   3. **文字**（prose）：註解、rules、AGENTS.md、skills，也就是「無法強制執行、要靠 agent 判斷」的東西。要少用，但她仍推薦用 pstack 的 `/create-verification-skill`。
   4. **人工審查**（human review）：「最難擴大規模」。agent 交程式碼的速度太快，不可能仔細審查每個 PR，所以這份心力要花在槓桿最高的地方：設計一個讓 agent 預設就做對的環境。
2. **為什麼第一層最重要**：「agent 愛照抄現有的東西、走最短路徑，所以讓簡單的做法就是對的做法（make the easy thing the right thing）。」用程式碼把一整類問題消除，之後就不用再想它。
3. **倒金字塔**：大部分心力放在最上面，最少放在最下面。她說程式碼庫的改進是確定性的，比較省 token，也讓人晚上睡得比較安穩。
4. **貼文本身就是給 agent 的提示詞**：開頭要讀者把貼文或連結直接交給 agent。後半段要 agent 安裝 pstack（`github.com/cursor/plugins/tree/main/pstack`）、開一個新專案，接著做幾件事：讀她在 Slack 與 code review 留下的回饋，用 `/recall` 讀過去的對話紀錄，用 `/correct`、`/architect` 從過去的 commit 找出 agent 最常犯的錯，再提出讓程式碼對 agent 更友善的重構計畫。開放問題要用做原型來回答，不要丟回給她；計畫要有真實資料支撐。開始前先用 `/sharpen`、`/in-your-own-words` 和她確認這份提示詞。

## 值得注意的主張

- **和演講的分層不同**：貼文的四層是「程式碼庫、靜態分析（含驗證）、文字、人工審查」。演講逐字稿的四層是「程式碼庫、確定性檢查、驗證、文字規則」，驗證獨立成一層，也沒有提到人工審查（[[src-all-code-is-slop-talk]]）。一個月內框架有調整（推論）。
- **「人工審查在最底層」找到出處**：二手整理說「最底下的尖端是人工審查」（[[src-agent-mistakes-into-checks]]），逐字稿裡沒有這句（[[src-all-code-is-slop-talk]]）。這則貼文確實把人工審查列為第 4 層，所以二手整理的說法有一手依據。不過貼文沒有用「最貴的資源」這個說法，她的原話是「最難擴大規模」。
- **驗證放在靜態分析層**：貼文把 TLA+ 這類形式化驗證和 lint、測試歸在同一層，理由都是能提前抓問題。
- 貼文的按讚與瀏覽數（約 7K 讚、79 萬次瀏覽）是取得當下的快照，不代表內容正確。

## 影響的頁面

- 新增：本頁
- 更新：[[trust-pyramid]]（並列貼文與演講兩個版本；人工審查層改引本來源；未解問題「貼文尚未讀取」改為已讀）、[[lauren-tan]]、[[cursor]]、[[src-poteto-fyi-sources]]（待研究清單打勾）、[[overview]]、[[index]]

## 疑問與後續

- 演講把驗證獨立成一層、拿掉人工審查，是刻意修改，還是演講時間有限而省略？可以查 2026-09-21 的 X 演講〈here's how i shipped 2,500 PRs〉或之後的訪談（見 [[src-poteto-fyi-sources]]）。
- 貼文提到 `/create-verification-skill`、`/correct`、`/architect`、`/recall`、`/sharpen`、`/in-your-own-words`、`/poteto-mode` 等 pstack 技能。讀 pstack repo 可以知道它們實際怎麼運作，也可以和 [[superpowers]] 比較。
