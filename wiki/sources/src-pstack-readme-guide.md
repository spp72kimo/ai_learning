---
title: pstack README 與官方 Guide
type: source
source_type: other
author: Lauren Tan (@poteto)
raw: raw/2026-12-14-pstack-readme-guide.md
tags: [AI 代理, AI 輔助開發, 代理技能, 工具]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# pstack README 與官方 Guide

> **來源註記**：這是 [[lauren-tan|Lauren Tan]] 本人寫的一手文件，放在 `github.com/cursor/plugins` 的 `pstack/` 資料夾，讀的是 2026-12-13 的 commit `0a7e681`（plugin.json 版本 0.15.51）。raw 收了 README、Guide 的目錄頁與 10 章、Claude Code 對照文件；Guide 的 6 張插圖沒有存。repo 會持續更新，內容可能和讀取當時不同。

## 一句話總結

[[pstack]] 是 Lauren Tan 的代理技能外掛，主張「想走得快，先走得深」（if you want to go fast, go deep first）。它用一個入口技能 `/poteto-mode` 把任務分派到 22 本 playbook，靠驗證和確定性檢查讓人敢放手平行跑多個 agent，甚至讓 agent 整晚自己跑。

## 重點

1. **定位**：README 說 pstack 是她「每天在 Cursor 用來交付高品質程式碼」的技能，目標是寫更少但品質更高的程式碼，不是追求行數。能信任單一 agent 寫出可驗證的程式碼，才能「無懼地平行」（fearless parallelism）。支援 Cursor（`/add-plugin pstack`）和 [[claude-code|Claude Code]]（`/plugin marketplace add cursor/plugins` 再 `/plugin install pstack@cursor-plugins`，指令要加 `pstack:` 前綴）。
2. **一個入口**：`/poteto-mode` 讀需求、選 playbook（調查、修 bug、效能、功能、重構、原型、開 PR、整晚自主執行等 22 本），把步驟原文抄進待辦清單，再依步驟呼叫其他技能。Guide 建議不要在提示詞裡列技能順序，playbook 已經排好了，手寫的順序通常會漏步驟。
3. **好提示詞的五個元素**：目標、可以通過或失敗的完成條件、想看到的證據、已知資訊、真正的限制（例如「先重現」「先不要改程式」）。兩件事先別說：怎麼做，以及你對原因的猜測，因為猜測會把 agent 的搜尋範圍限縮到你指的地方。
4. **先理解再動手**：`/how` 解釋現在的程式怎麼運作，`/why` 從 commit 和 PR 討論找出為什麼這樣寫，`/teach` 把兩者合成一份解釋，`/recall` 從自己的舊對話重建脈絡。
5. **設計用程式碼來規劃**：`/architect` 先畫出兩種型別與模組形狀再選一種；`/arena` 讓多個模型平行做同一題，再挑最好的部分合併；`/interrogate` 讓其他模型試著弄壞變更，只保留重跑後確實能重現的發現。README 說 pstack 刻意沒有規劃技能：「我不相信規劃，最好的規格就是程式碼。」
6. **驗證是整套的核心**：「能編譯」不算證據，要檢查真正的產物。Guide 說驗證是大多數 agent 工作裡最慢的一步，因為通常要等人；讓 agent 能自己驗證，人就不再是瓶頸。新手在安裝時最該接受的是 `/create-verification-skill`，它為專案產生一個能像使用者一樣操作 app 的驗證技能，Guide 說這是整份指南裡回報最大的一項。
7. **形式化驗證**：`/create-formal-verification-skill` 針對測試很難碰到的情境（並行、重試、狀態機、解析器）驗證一個性質，預設用 TLA+。它會先讓檢查在故意弄壞的程式碼上失敗一次，因為「沒看過失敗的檢查什麼也證明不了」。`/statechart` 把 TLA+ 模型畫成給 PM 或設計師看的狀態圖。
8. **讓 agent 整晚自己跑之前先贏得信任**：四個條件都成立才讓迴圈自主執行，否則就在旁邊看。四個條件是：自己做過一次或看 agent 做過，知道好結果長什麼樣；agent 有和你一樣的工具與訊號；每個階段都能證明成果，不合格時能停下整條線；讀過幾份對話紀錄，並把反覆出現的失敗變成工具、技能或檢查。
9. **整晚的交接契約**：目標、完成條件、權限、逃生口。「做 4 小時」不是完成條件，agent 沒東西可檢查。每一輪做一個最小改動、檢查一次、記一列決策日誌，沒幫助的改動直接丟掉。早上用 `/show-me-your-work` 審查決策日誌，另一個模型家族的審查者會先標出值得注意的地方。
10. **讓 agent 不再犯同樣的錯**：同一個錯一直要人糾正，修正就該放進 repo，而不是放進下一次的提示詞。`/correct` 依「守得多牢」排序修法：先用架構讓錯誤不可能發生，再用型別或 lint／CI 擋下（錯誤訊息要寫出修法），再用測試抓到，最後才寫成文件或 agent 規則，因為「agent 跳過規則時什麼都不會失敗」。Guide 特別說：「**人工審查不在這份清單上。**每個 PR 都要靠審查者抓同一個錯，本身就是這個做法要解決的問題。」
11. **刪減給 agent 看的文字**：`/no-prose` 盤點 `AGENTS.md`、`CLAUDE.md`、rules、skills，把能強制執行的規則改寫成程式碼、型別、lint 或測試，刪掉重複的文字；剩下的文字要通過盲測消融（blinded ablation）才能留下。
12. **測試技能修改**：技能的修改會影響之後每一次執行，所以要盲測。被評估的 agent 不能知道自己在被評估，因為知道就會表現不同（觀察者效應）。
13. **原則名稱當方向盤**：pstack 有 24 條原則，每條是一個短技能。使用者不用叫出原則，只要在對話中說出名稱（例如「apply prove it works」），一個詞就能取代一段指示；agent 回覆時要說出哪條原則改變了哪個決定。
14. **Claude Code 對照文件**：pstack 的技能用 Cursor 的名詞撰寫，在 Claude Code 裡由一份對照表轉換：`Task` 對應 `Agent`、Cursor 雲端 agent 對應 worktree、`.cursor/rules/` 對應 `CLAUDE.md`。Cursor Automations、Bugbot 等 Cursor 專屬功能在 Claude Code 會略過並註明一行。

## 值得注意的主張

- **作者的工作經歷**：README 自述「在 Meta、Netflix 和 Cursor 處理過數百萬行程式碼」，也是 React 核心團隊成員；並說這些是她「每天在 Cursor」使用的技能。這和她在 2026-11 演講自稱在 SpaceXSI 做 Grok Bot 的說法要一起看（[[src-all-code-is-slop-talk]]）。README 的撰寫時間無法從單一 commit 判斷。
- **人工審查被移出修正清單**：貼文版金字塔把人工審查放在最底層（[[src-trust-inverse-pyramid-post]]），Guide 則直接說人工審查不在修正清單上。兩者方向一致，都把它當成最該避免依賴的一層（推論）。
- **「最好的規格就是程式碼」**：和[[sdd|規格驅動開發（SDD）]]先寫規格的方向相反。
- 技能的預設模型是 Opus 5.5、Fable 5.2 和 Gemini 4 Neon，這是讀取當時的設定，會隨版本改變。

## 影響的頁面

- 新增：本頁、[[pstack]]
- 更新：[[trust-pyramid]]、[[lauren-tan]]、[[cursor]]、[[claude-code]]、[[superpowers]]、[[agent-skills]]、[[sdd]]、[[lint]]、[[src-poteto-fyi-sources]]、[[overview]]、[[index]]

## 疑問與後續

- README 說「在 Cursor 每天使用」，演講說在 SpaceXSI。兩者時間先後仍不清楚，可以查 YC Lightcone 或 Latent Space 的訪談（見 [[src-poteto-fyi-sources]]）。
- Guide 的 `/correct` 排序和本知識庫的 `CLAUDE.md`、`lint.py` 分工可以直接對照，見 [[src-pstack-skills-selected]] 的「疑問與後續」。
- 22 本 playbook 和其他 49 個技能沒有讀。下一步值得讀的是 `principle-prove-it-works`、`figure-it-out`、`show-me-your-work`，以及 Eval playbook 的盲測設計。
