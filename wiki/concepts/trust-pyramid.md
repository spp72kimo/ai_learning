---
title: 信任金字塔（把 agent 的錯誤變成檢查）
type: concept
tags: [AI 代理, AI 輔助開發, lint, 程式碼審查]
sources: ["[[src-agent-mistakes-into-checks]]", "[[src-superpowers-tdd-skill]]", "[[src-poteto-comments-to-lint]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 信任金字塔（把 agent 的錯誤變成檢查）

## 定義

[[lauren-tan|Lauren Tan]] 提出的優先順序，說明要從 AI 代理（agent）得到可信的程式碼，工程師的心力該投在哪裡。她畫成倒三角，越寬的層越該投資（[[src-agent-mistakes-into-checks]]）：

1. **程式碼庫本身**：API 設計、架構、重構。
2. **確定性檢查**：不依賴模型判斷的 [[lint]]、型別、編譯器、測試。
3. **驗證**：agent 自己執行程式的執行期驗證，以及形式化驗證。
4. **文字規則**：AGENTS.md、rules 檔、[[agent-skills|skills]]，任何需要模型去詮釋的指示。

最底下的尖端是人工審查，是系統裡最貴的資源（[[src-agent-mistakes-into-checks]]）。

## 重點

- **修正的順序和直覺相反**：很多人遇到 agent 犯錯，就在 prompt 或 rules 檔多寫一行「不要這樣做」。她把順序倒過來，先問兩件事：能不能變成確定性檢查，在寫下當下就擋住？能不能改設計，讓錯誤寫法根本寫不出來？兩個答案都是否，才寫進 rules 檔（[[src-agent-mistakes-into-checks]]）。
- **程式碼庫是 agent 最大的輸入**：留在程式碼裡的權宜寫法會被下一個 agent 當成既定模式照抄。所以擋住新錯誤之後，還要回頭清掉既有的錯誤範例（[[src-agent-mistakes-into-checks]]）。
- **lint 的錯誤訊息是寫給 agent 看的**：她的團隊禁掉約 99% 的註解，改成 lint 規則，錯誤訊息直接告訴 agent 去修根本原因（[[src-agent-mistakes-into-checks]]）。
- **為什麼要禁註解**：agent 用 `setTimeout`、`requestAnimationFrame` 拖延時間來掩蓋渲染時序或競態條件時，常會補一段看似專業的註解替這種寫法辯護。下一個 agent 會把這種註解當成團隊慣例照抄，技術債因此擴散。lint 的錯誤訊息要寫成修復指南，例如請 agent 檢查狀態依賴、改用事件回呼或生命週期 hook，不能只寫「禁止使用」（[[src-poteto-comments-to-lint]]，三手資料，錯誤訊息範例沒有附引用）。
- **文字規則沒有消失**：需要判斷、無法編碼成檢查的事情，仍然放在文字規則層。爆紅貼文「每個錯誤都變成 lint，而不是 prompt」省略了這一點（[[src-agent-mistakes-into-checks]]）。
- **規模是建好環境之後的結果**：她一個月約 3,000 個 PR、團隊 revert 率約 0.5%，是先花約六個月調整環境之後才達到的。這些是自述數字，不是對照實驗（[[src-agent-mistakes-into-checks]]）。
- **檢查本身也要回頭驗證**：文章作者把 74 則修正筆記分成可刪 17、可改寫成檢查 23、只能留文字 34，並發現 3 個檢查一直在驗證錯的版本（[[src-agent-mistakes-into-checks]]）。

### 在本知識庫的對應（推論）

| 金字塔層 | 本知識庫的對應 |
| --- | --- |
| 程式碼庫本身 | 目錄結構與命名規範，例如 `src-` 前綴避免檔名衝突 |
| 確定性檢查 | `scripts/lint.py` 加 `scripts/hooks/pre-commit`，有 ERROR 就擋下 commit |
| 驗證 | 目前沒有對應：沒有機制檢查主張是否真的出自來源 |
| 文字規則 | `CLAUDE.md`，以及 Superpowers 等技能 |
| 人工審查 | 使用者讀 ingest 回報、同意 lint 修正 |

本知識庫在引用檢查上已經照這個順序做了：先用腳本 WARN 篩出整段沒引用的地方，主張是否忠於來源再交給 LLM 判斷（推論，見 [[2026-12-14-lint-in-this-wiki]]）。

## 與其他概念的關係

- [[lint]]：金字塔第二層的代表工具。在 agent 時代，lint 規則多了一個用途：把 agent 反覆犯的錯固定下來（[[src-agent-mistakes-into-checks]]）。
- [[agent-skills|代理技能]]：屬於最窄的文字規則層。[[superpowers|Superpowers]] 選擇把技能寫得更強硬，金字塔則主張盡量把規則移出這一層（推論）。
- [[tdd|TDD]]：測試屬於第二層的確定性檢查。TDD 先寫測試再寫程式，和「先建檢查再放手」的方向相同（推論）。
- [[sdd|SDD]]：SDD 的規格是文字，若規格可驗證，就能往上移到檢查層（推論）。
- [[pull-request|Pull Request]]：金字塔越上層做得好，PR 剩下要人審查的部分就越少；她團隊的審查已縮小成看 agent 交出的驗證產物（[[src-agent-mistakes-into-checks]]）。

## 矛盾與未解問題

- **和 Superpowers 的路線有張力**：[[superpowers|Superpowers]] 的做法是把文字規則寫得更有說服力，例如全大寫鐵律、預先反駁藉口（[[src-superpowers-tdd-skill]]）。信任金字塔則主張文字規則是最後手段（[[src-agent-mistakes-into-checks]]）。兩者不一定衝突：Superpowers 的技能多半在規範流程，例如先寫測試，而流程本身很難寫成確定性檢查（推論）。
- 主要來源是二手部落格整理（[[src-agent-mistakes-into-checks]]）；另一份是 Perplexity 回答，屬三手資料，講的是同一場演講，不算獨立驗證（[[src-poteto-comments-to-lint]]）。數字都是講者自述，沒有第三方驗證。一人一個月 3,000 個 PR 的 PR 大小、類型與 token 用量都沒有公開（[[src-agent-mistakes-into-checks]]）。
- 金字塔對非程式的工作（例如寫作、知識庫）適用到什麼程度？文章作者的經驗是腳本只能標出模式，標出的不一定是問題，也查不了事實（[[src-agent-mistakes-into-checks]]）。

## 來源

- [[src-agent-mistakes-into-checks]]
- [[src-superpowers-tdd-skill]]
- [[src-poteto-comments-to-lint]]
