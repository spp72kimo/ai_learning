---
title: 「少寫註解，多寫 lint」是什麼意思（Perplexity 回答）
type: source
source_type: other
author: 未知（Perplexity 的 AI 回答，引用 Threads 使用者 albert.poyu 的貼文）
raw: raw/2026-12-14-poteto-comments-to-lint.md
tags: [AI 代理, AI 輔助開發, lint, 程式碼註解]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# 「少寫註解，多寫 lint」是什麼意思（Perplexity 回答）

> **可信度註記**：這是 Perplexity 的 AI 回答，原始標題是「你知道 X 上面的 Poteto嗎？」。回答中的每一則引用都指向同一則 Threads 貼文，作者是 albert.poyu，貼文本身也是二手整理，所以這份資料算三手。部分段落沒有附引用，包括 lint 錯誤訊息的範例，可能是 Perplexity 自己舉的例子。Poteto 是 [[lauren-tan|Lauren Tan]] 的網路代號。

## 一句話總結

這份回答解釋 [[src-agent-mistakes-into-checks]] 裡的一句話：agent 常用延遲執行掩蓋時序問題，再寫註解替權宜寫法辯護；下一個 agent 會把這種註解當成團隊慣例照抄。所以 Lauren Tan 的團隊禁掉大部分註解，改用 [[lint]] 規則把這類寫法擋掉，並在錯誤訊息裡告訴 agent 怎麼修根本原因。

## 重點

1. **問題的來源**：前端或非同步開發常遇到資料還沒回來、DOM 還沒渲染完，或競態條件（race condition）讓測試失敗。這時 agent 最容易採取的捷徑，是用 `setTimeout` 或 `requestAnimationFrame` 拖延幾十毫秒，讓畫面「剛好」能動。
2. **註解讓技術債擴散**：agent 接著會補一段很有說服力的註解，例如「等待元件完成渲染後再執行聚焦，避免與父層狀態更新衝突」。人類知道這只是權宜之計，但下一個 agent 會把程式碼庫裡的註解當成「最佳實踐」和「專案慣例」，遇到類似問題就照抄，技術債因此倍增。
3. **三項對策**：
   - **禁掉絕大多數註解**：讓 agent 沒辦法替爛程式碼「寫辯護詞」，逼程式碼本身寫得夠清楚。
   - **封鎖常見的掩蓋手法**：把 `setTimeout`、`requestAnimationFrame` 等容易被拿來拼湊的寫法，寫進專案自訂的 lint 規則。
   - **錯誤訊息就是修復指南**：不只寫「禁止使用 setTimeout」，而是寫成「禁止以 setTimeout 繞過渲染時序問題，請檢查狀態依賴，改用明確的事件回呼或正確的生命週期 hook，解決根本原因」。這個範例沒有附引用。
4. **對開發流程的影響**：agent 想偷懶時，CI 或本機 lint 會擋下來，並把錯誤訊息回傳給 agent。agent 過不了檢查，只能回頭追查真正的狀態流和事件順序。
5. **和信任金字塔的關係**：與其在 `AGENTS.md` 裡反覆叮嚀「請不要亂用 setTimeout」，不如寫一條 lint 規則直接擋掉錯誤寫法。回答把這說成[[trust-pyramid|信任金字塔]]的核心精神。

## 值得注意的主張

- **註解是寫給下一個 agent 看的輸入**：[[src-agent-mistakes-into-checks]] 已經提到權宜寫法會被照抄。這份回答多補了一層：註解會讓權宜寫法看起來像正當做法，所以照抄的機率更高。
- lint 的錯誤訊息有兩個讀者：人類和 agent。寫給 agent 的版本要說明怎麼修，不能只說禁止什麼。
- Threads 貼文的網址寫著「一個月合併 11,000 個 PR、revert 率約 0.5%、Grok Bot 團隊」，和 [[src-agent-mistakes-into-checks]] 的團隊數字一致。
- 「禁掉約 99% 的註解」是否會讓程式碼更難給人類閱讀，回答沒有討論。

## 影響的頁面

- 新增：本頁
- 更新：[[trust-pyramid]]（補上註解讓權宜寫法擴散的機制，以及錯誤訊息的寫法）、[[lint]]（agent 時代的用法補上錯誤訊息就是修復指南）、[[lauren-tan]]（sources 加上本頁）、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 錯誤訊息的範例出自演講，還是 Perplexity 自己舉的例子？可以對照[官方逐字稿頁面](https://ai.engineer/code/2026/talks/lauren-tan)。（2026-12-14 已由 [[src-all-code-is-slop-talk]] 回答：範例不在逐字稿裡。另外，逐字稿說計時器是在補 VS Code 命令式與 React 宣告式的架構衝突，不是本回答說的渲染時序或競態條件。）
- 「禁掉 99% 的註解」裡，保留下來的那 1% 是哪些註解？例如是否只留下解釋「為什麼」的註解。
- 本知識庫的 `scripts/lint.py` 目前的錯誤訊息，是寫給人看，還是像這裡說的一樣會告訴 agent 怎麼修（推論）？
