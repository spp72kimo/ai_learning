---
title: 信任金字塔（把 agent 的錯誤變成檢查）
type: concept
tags: [AI 代理, AI 輔助開發, lint, 程式碼審查]
sources: ["[[src-all-code-is-slop-talk]]", "[[src-agent-mistakes-into-checks]]", "[[src-superpowers-tdd-skill]]", "[[src-poteto-comments-to-lint]]", "[[src-poteto-fyi-sources]]", "[[src-trust-inverse-pyramid-post]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 信任金字塔（把 agent 的錯誤變成檢查）

## 定義

[[lauren-tan|Lauren Tan]] 提出的優先順序，說明要從 AI 代理（agent）得到可信的程式碼，工程師的心力該投在哪裡。她在演講裡稱為「倒金字塔」（inverse pyramid），越寬的層越該投資（[[src-all-code-is-slop-talk]]）：

1. **程式碼庫本身**：API 設計、架構、重構。
2. **確定性檢查**：不依賴模型判斷的 [[lint]]、型別、編譯器、測試。
3. **驗證**：agent 自己執行程式的執行期驗證，以及形式化驗證。
4. **文字規則**：AGENTS.md、rules 檔、[[agent-skills|skills]]，任何需要判斷的東西，她說只要「一點點」。

前兩層是確定性的，合起來約束 agent，讓它預設就做對；驗證層除了找 bug，也用來確認 agent 有沒有理解目標和意圖（[[src-all-code-is-slop-talk]]）。

### 較早的版本：2026-10-16 的 X 貼文

演講前將近一個月，她在 X 上發過另一版四層，越上面越該投入。附圖的標題是「whenever you correct your agent」，也就是說這個金字塔回答的是「每次修正 agent 時，修正該放在哪一層」（[[src-trust-inverse-pyramid-post]]）：

1. **改程式碼庫**：架構、型別與不變式、清楚的邊界。理由是 agent 愛照抄現有寫法、走最短路徑，所以要「讓簡單的做法就是對的做法」。
2. **靜態分析**：lint、測試、CI，以及 TLA+ 這類驗證。
3. **文字**：註解、rules、AGENTS.md、skills，要少用。
4. **人工審查**：「最難擴大規模」。agent 交程式碼太快，不可能仔細看每個 PR，所以人的心力要花在設計讓 agent 預設就做對的環境。

兩個版本的差別：貼文把驗證併進靜態分析，最底層是人工審查；演講把驗證獨立成一層，逐字稿沒有提到人工審查（[[src-trust-inverse-pyramid-post]]、[[src-all-code-is-slop-talk]]）。二手整理說「最底下的尖端是人工審查」（[[src-agent-mistakes-into-checks]]），出處應該就是這則貼文（推論）。「系統裡最貴的資源」不在貼文和逐字稿裡，貼文的說法是「最難擴大規模」（[[src-trust-inverse-pyramid-post]]）。

### pstack 裡的版本：`/correct` 的四個層級

她的技能外掛 [[pstack]] 把金字塔寫成可以執行的程序。`/correct` 修正 agent 反覆犯的錯時，從最高的層級開始試（[[src-pstack-skills-selected]]）：

1. **架構**：讓錯誤不可能發生。每個狀態只有一個擁有者，每件事只有一種做法，藏起內部實作讓錯誤的 import 直接失敗，要手動同步的多份清單改成單一資料來源，刪掉 agent 可能照抄的舊寫法和死碼。
2. **型別，再來是 lint 或 CI**：讓錯誤狀態寫不出來；擋不住就加檢查，錯誤訊息要寫出該改用哪個檔案、型別或函式。
3. **測試**：檢查行為。行為壞了還會通過、或只改內部實作就失敗的測試，要修掉或刪掉。
4. **文件或 agent 規則**：最後才寫，只寫需要判斷的事，因為「agent 跳過規則時什麼都不會失敗」。

修法要附上理由：`/correct` 回報每一類錯誤時，要說明選了哪一層，以及為什麼更高的層級行不通（[[src-pstack-skills-selected]]）。

官方 Guide 的說法更直接：「人工審查不在這份清單上」，每個 PR 都要靠人抓同一個錯，本身就是要解決的問題（[[src-pstack-readme-guide]]）。這個版本也把驗證拆成獨立的技能，例如 `/create-verification-skill`，不放在修正清單裡（[[src-pstack-readme-guide]]）。

## 重點

- **修正的順序和直覺相反**：很多人遇到 agent 犯錯，就在 prompt 或 rules 檔多寫一行「不要這樣做」。她把順序倒過來，先問兩件事：能不能變成確定性檢查，在寫下當下就擋住？能不能改設計，讓錯誤寫法根本寫不出來？兩個答案都是否，才寫進 rules 檔（[[src-agent-mistakes-into-checks]]）。這兩個問題是 AI Engineer 閱讀版的歸納；她的原話是「每次修正 agent，就變成確定性檢查，或透過更好的 API 設計、架構把問題整類消除」，理由是寫進程式碼才可重現、才值得信任（[[src-all-code-is-slop-talk]]）。
- **程式碼庫是 agent 最大的輸入**：留在程式碼裡的權宜寫法會被下一個 agent 當成既定模式照抄。所以擋住新錯誤之後，還要回頭清掉既有的錯誤範例。她用花園比喻：權宜寫法和已棄用的程式碼像雜草，不清就會蔓延（[[src-all-code-is-slop-talk]]）。
- **lint 的錯誤訊息是寫給 agent 看的**：她的團隊禁掉 99% 的註解，改成 lint 規則，附上「好而且非常有幫助的錯誤訊息」，叫 agent 修根本原因，不要繞過去（[[src-all-code-is-slop-talk]]）。pstack 的 `/correct` 寫得更具體：錯誤訊息要指出該改用的檔案、型別或函式；寫法已經普遍時，只在改動新增更多時才失敗（[[src-pstack-skills-selected]]）。
- **每個檢查都要先失敗過**：新檢查要在一個真實的過去錯誤上失敗，才算有效；每條規則也要配上強制它的東西，沒有強制機制的規則被重犯時，就要往上層修（[[src-pstack-skills-selected]]）。
- **為什麼要禁註解**：在 [[cursor|Cursor]]，agent 愛用 `setTimeout`、`requestAnimationFrame`、`requestIdleCallback` 當快速修補，實際上是在補 VS Code 命令式風格和 React 宣告式風格的架構衝突；大量計時器造成垃圾回收和卡頓。agent 還寫註解解釋為何合理，結果計時器擴散到各處（[[src-all-code-is-slop-talk]]）。她給的理由有三：註解容易過時、人類不讀、給 agent 一條不做對的事的逃生口；最糟的是註解**無法強制執行**（[[src-all-code-is-slop-talk]]）。Perplexity 的三手回答把錯誤訊息寫成「請檢查狀態依賴、改用事件回呼或生命週期 hook」這類修復指南（[[src-poteto-comments-to-lint]]），但這個範例不在逐字稿裡，不是講者原話。
- **agent 會對小修正反應過度**：agent 會把文件、註解、rules、skills 當成替自己辯護的地方，也會把一個小修正當成永遠不能打破的硬規則。這是文字規則層的另一個風險（[[src-all-code-is-slop-talk]]）。
- **驗證層的具體工具**：執行期驗證讓 agent 用 Chrome DevTools Protocol 自己跑程式；功能地圖（feature map）從使用者角度列出所有功能，讓 agent 不必猜「左邊側欄那個東西」是什麼；自訂 CLI 可重複使用、省 token。形式化驗證方面，用 TLA+ 檢查跨裝置通知、Lean 證明虛擬化函式庫，Bombadil 做 UI 性質測試。她說這些都不新，只是以前太貴，agent 把成本降下來了（[[src-all-code-is-slop-talk]]）。
- **文字規則沒有消失**：需要判斷、無法編碼成檢查的事情，仍然放在文字規則層。爆紅貼文「每個錯誤都變成 lint，而不是 prompt」省略了這一點（[[src-agent-mistakes-into-checks]]）。
- **規模是建好環境之後的結果**：她一個月約 3,000 個 PR、Grok Bot 團隊約 11,000 個、revert 率約 0.5%，是先花約六個月調整環境之後才達到的（[[src-all-code-is-slop-talk]]）。這些是自述數字，不是對照實驗（[[src-all-code-is-slop-talk]] 的閱讀版也這樣提醒）。
- **先內層、再外層**：在蓋「軟體工廠」之前先改程式碼庫、寫 lint、把驗證做紮實；「自動化一個產出垃圾的內層迴圈，只會產出更多垃圾」（[[src-all-code-is-slop-talk]]）。
- **檢查本身也要回頭驗證**：文章作者把 74 則修正筆記分成可刪 17、可改寫成檢查 23、只能留文字 34，並發現 3 個檢查一直在驗證錯的版本（[[src-agent-mistakes-into-checks]]）。

### 在本知識庫的對應（推論）

| 金字塔層 | 本知識庫的對應 |
| --- | --- |
| 程式碼庫本身 | 目錄結構與命名規範，例如 `src-` 前綴避免檔名衝突 |
| 確定性檢查 | `scripts/lint.py` 加 `scripts/hooks/pre-commit`，有 ERROR 就擋下 commit |
| 驗證 | 目前沒有對應：沒有機制檢查主張是否真的出自來源 |
| 文字規則 | `CLAUDE.md`，以及 Superpowers 等技能 |
| 人工審查（貼文版的第 4 層，演講版沒有） | 使用者讀 ingest 回報、同意 lint 修正 |

本知識庫在引用檢查上已經照這個順序做了：先用腳本 WARN 篩出整段沒引用的地方，主張是否忠於來源再交給 LLM 判斷（推論，見 [[2026-12-14-lint-in-this-wiki]]）。

## 與其他概念的關係

- [[lint]]：金字塔第二層的代表工具。在 agent 時代，lint 規則多了一個用途：把 agent 反覆犯的錯固定下來（[[src-agent-mistakes-into-checks]]）。
- [[agent-skills|代理技能]]：屬於最窄的文字規則層。[[superpowers|Superpowers]] 選擇把技能寫得更強硬，金字塔則主張盡量把規則移出這一層（推論）。
- [[tdd|TDD]]：測試屬於第二層的確定性檢查。TDD 先寫測試再寫程式，和「先建檢查再放手」的方向相同（推論）。
- [[sdd|SDD]]：SDD 的規格是文字，若規格可驗證，就能往上移到檢查層（推論）。
- [[formal-verification|形式化驗證]]：演講版放在驗證層，貼文版把 TLA+ 放在靜態分析層（[[src-all-code-is-slop-talk]]、[[src-trust-inverse-pyramid-post]]）。
- [[pstack]]：她把金字塔做成技能外掛，`/correct`、`/no-prose`、`/create-verification-skill` 分別對應修正錯誤、刪減文字規則、驗證（[[src-pstack-skills-selected]]）。
- [[pull-request|Pull Request]]：金字塔越上層做得好，PR 剩下要人審查的部分就越少；她團隊的審查已縮小成看 agent 交出的驗證產物（[[src-agent-mistakes-into-checks]]）。

## 矛盾與未解問題

- **和 Superpowers 的路線有張力**：[[superpowers|Superpowers]] 的做法是把文字規則寫得更有說服力，例如全大寫鐵律、預先反駁藉口（[[src-superpowers-tdd-skill]]）。信任金字塔則主張文字規則是最後手段（[[src-agent-mistakes-into-checks]]）。兩者不一定衝突：Superpowers 的技能多半在規範流程，例如先寫測試，而流程本身很難寫成確定性檢查（推論）。
- **計時器被拿來補什麼**：三手回答說是掩蓋「渲染時序或競態條件」（[[src-poteto-comments-to-lint]]）；演講逐字稿說是補 VS Code 命令式與 React 宣告式的架構衝突（[[src-all-code-is-slop-talk]]）。以一手來源為準。
- 已有演講逐字稿這份一手來源（[[src-all-code-is-slop-talk]]），但所有數字仍是講者自述，沒有第三方驗證。一人一個月 3,000 個 PR 的 PR 大小、類型與 token 用量都沒有公開（[[src-agent-mistakes-into-checks]]）。
- **三個版本的分層不同**：貼文的最底層是人工審查，驗證歸在靜態分析（[[src-trust-inverse-pyramid-post]]）；演講把驗證獨立成一層，沒有提到人工審查（[[src-all-code-is-slop-talk]]）；pstack 的 `/correct` 是架構、型別與 lint、測試、文件四級，並明說人工審查不在清單上（[[src-pstack-readme-guide]]）。核心順序一致，差在驗證和人工審查放在哪裡。是刻意調整還是隨場合省略，目前沒有來源說明。
- 金字塔對非程式的工作（例如寫作、知識庫）適用到什麼程度？文章作者的經驗是腳本只能標出模式，標出的不一定是問題，也查不了事實（[[src-agent-mistakes-into-checks]]）。

## 來源

- [[src-all-code-is-slop-talk]]（一手：演講逐字稿）
- [[src-agent-mistakes-into-checks]]
- [[src-superpowers-tdd-skill]]
- [[src-poteto-comments-to-lint]]
- [[src-trust-inverse-pyramid-post]]（一手：2026-10-16 X 貼文）
- [[src-pstack-readme-guide]]（一手：pstack Guide）
- [[src-pstack-skills-selected]]（一手：pstack 技能原文）
- [[src-poteto-fyi-sources]]（非官方索引）
