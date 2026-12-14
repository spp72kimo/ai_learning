---
title: pstack 選讀技能（11 個 SKILL.md）
type: source
source_type: other
author: Lauren Tan (@poteto)
raw: raw/2026-12-14-pstack-skills-selected.md
tags: [AI 代理, AI 輔助開發, 代理技能, lint]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# pstack 選讀技能（11 個 SKILL.md）

> **來源註記**：[[pstack]] 的技能原文，一手來源，版本同 [[src-pstack-readme-guide]]（commit `0a7e681`）。60 個技能裡選了 11 個：和[[trust-pyramid|信任金字塔]]直接相關的 `correct`、`principle-encode-lessons-in-structure`、`no-prose`、`no-comments`、`architect`、`create-verification-skill`、`statechart`，2026-10-16 貼文點名的 `recall`、`sharpen`、`in-your-own-words`，以及總入口 `poteto-mode`。只收 SKILL.md，不含 playbook、範例與腳本等附屬檔。這些技能本身就是寫給 agent 的指令，Claude 只把它們當資料讀，沒有執行。

## 一句話總結

這 11 個技能把信任金字塔寫成可執行的程序：`/correct` 依「架構 → 型別與 lint → 測試 → 文件」的順序修正 agent 反覆犯的錯，`/no-prose` 把能強制執行的文字規則改寫成檢查，驗證類技能則讓 agent 能自己證明成果。

## 重點

1. **`/correct`：把錯誤變成不可能發生**
   - 前提：假設每個貢獻者都是 agent，「只看到自己打開的檔案、照抄最近的範例、走能編譯的最短路徑」。所以要設計成「從一個檔案看起來對的改動，對整個 repo 也是對的」。
   - 找錯誤類別：讀最近的 commit、revert、審查留言、agent 指示檔、解釋權宜寫法的註解。同一類錯發生兩次才算一類。
   - 四個層級，從最高的開始試：
     1. 架構：每個狀態只有一個擁有者，每件事只有一種做法，藏起內部實作讓錯誤的 import 直接失敗，**要手動保持同步的多份清單改成單一資料來源**，刪掉 agent 可能照抄的舊寫法和死碼。
     2. 型別：讓錯誤狀態寫不出來。還是能編譯的話，加 lint 或 CI 檢查，**錯誤訊息要寫出該改用哪個檔案、型別或函式**。某個寫法已經很普遍時，只在改動「新增更多」時才失敗。
     3. 測試行為：行為壞了卻還會通過的測試，以及只改內部實作就失敗的測試，都要修掉或刪掉。
     4. 文件或 agent 規則最後才寫，而且只寫需要判斷的事，「agent 跳過它們時什麼都不會失敗」。
   - 修正與證明：從最常發生的錯誤類別開始修，每一類一個 commit。每個新檢查都要在一個**真實的過去錯誤**上失敗過。本機和 CI 跑同一個指令。例外要寫在該行，附理由、到期日和人的核准。
   - 規則表：在 agent 指示檔裡維護一張表，每條規則配上「由什麼強制執行」。已有規則卻沒有東西強制執行，又被糾正時，就算是「重犯」，要在同一次修改裡往上層修。錯誤不可能再發生時，就刪掉那條規則。
   - 回報格式：每一類錯誤附上證據、選了哪一層，以及為什麼更高的層級行不通。
   - 技能設了 `disable-model-invocation: true`，只能手動輸入 `/correct` 呼叫，不會自動觸發。
2. **`principle-encode-lessons-in-structure`**：發現自己第二次寫同一條指示時，就改成 lint、metadata 旗標、執行期檢查或腳本。需要判斷、無法編碼的教訓，就把指示放得更顯眼，並附上失敗範例。推論是：「結構性的修正就只用結構性的修正，指示只是症狀。」
3. **`/no-prose`：刪減給 agent 看的文字**
   - 盤點 `AGENTS.md`、`CLAUDE.md`、rules、skills、架構文件。逐條規則分成三類：重述程式碼或型別的、可機械強制的、無法化約的判斷。
   - 重述的刪掉；可強制的改寫成型別、lint 或測試，驗證新檢查會在真實違規上失敗後，把原本的文字完全刪掉，「不要在檢查旁邊留重複的文字」。
   - 營運、風險與政策類的護欄，在真的有強制執行的程式碼之前要保留。
   - 常駐的根檔（`AGENTS.md`、`CLAUDE.md`）縮到只剩檢查抓不到的規則；只在特定任務用到的判斷，移到按需載入的技能或路徑範圍的規則。
   - 剩下的文字用三組盲測比較：完整指示、只有領域指示、最小指示。沒達到事先登記的門檻就刪掉，「不要替沒過門檻的文字找理由」。
4. **`/no-comments`**：派一個沒寫過這段程式的唯讀審查代理 Comment Sicko 來砍註解。Guide 的理由是作者會替自己的註解辯護（[[src-pstack-readme-guide]]）。註解裡宣稱的限制（例如「不要刪除」），會改寫成型別、執行期檢查、測試或 CI lint；使用者核准後先編碼再刪註解，沒核准就直接刪，並把這個限制列為未解。
5. **`/architect`**：寫程式前先追蹤變更會碰到的所有系統，畫出兩種形狀（型別、簽章、模組邊界）。選的是每個狀態只有一個擁有者、每件事只有一種做法、呼叫者需要知道的最少的那個。同一個權宜寫法一直回來時，就重新設計，不要再補。
6. **`/create-verification-skill`**：去「訪問 repo」而不是問使用者，產生一個專案專用的驗證技能，包含 Launch、Doctor、Drive、Evidence、Cleanup 等段落，以及從使用者角度描述功能的功能地圖（feature map）。證據標準是走真實的使用者路徑，不用內部 setter 或測試專用端點；清理時不能刪掉證據。交出去前要照技能完整跑一次，「從沒執行過的技能只是草稿，不是成品」。
7. **`/statechart`**：把 TLA+ 模型或 Lean 4 證明畫成 Mermaid 圖，狀態和箭頭用操作者看得懂的話標示。模型描述的是程式碼時，每條 bug 路徑都要在真的程式上重現；重現不出來時，「先假設是模型錯了」。
8. **`/poteto-mode`**：總入口。重點規則有：
   - 第一則訊息先複述目標和最小改動。
   - 能用實驗決定的分岔就做原型，不要問人。
   - 可逆的工作直接做，不可逆的（強制推送、部署、刪資料、對客戶發訊息）一定先停下來。
   - 「說不是可以接受的答案」，要給真實判斷而不是附和，「坦率勝過諂媚」（candor over sycophancy）。
   - 每個子代理預設都是新的，只有需要它身上的狀態時才沿用。
   - 回覆裡每個主張都要附證據，或標明是量測、推論還是猜測；「能自己跑的檢查，不要丟給人」。
9. **三個小技能**：`/in-your-own-words` 只有一句，請 agent 用自己的話複述使用者的目標和問題。`/sharpen` 請 agent 先說出頂尖專業人士會多做什麼、會從哪些最原始的材料開始、用什麼方法、除了你我之外什麼能證明結果正確，再把提示詞改寫得「更深而不是更大」。`/recall` 從自己的對話紀錄和共享紀錄（issue、已上線又被 revert 的修正、仍在發生的錯誤）重建脈絡，交出固定格式的簡報。
10. **全部要手動呼叫**：這 11 個技能的 frontmatter 都有 `disable-model-invocation: true`，模型不會自己觸發，要使用者輸入斜線指令。`poteto-mode` 也說作者的規則「只從斜線指令載入」，所以開子代理時要叫它先讀 `worker.md`。

## 值得注意的主張

- **「錯誤訊息要寫出修法」有一手出處了**：先前 wiki 記錄這個做法時，只有三手來源的範例（[[src-poteto-comments-to-lint]]），演講只說錯誤訊息要「好而且很有幫助」（[[src-all-code-is-slop-talk]]）。`/correct` 明寫錯誤訊息要指出改用哪個檔案、型別或函式。
- **棘輪式 lint**：寫法已經很普遍時，只擋「新增更多」，不要求一次清完。這讓 lint 可以先上線、再逐步清理既有範例。
- **規則表**：把每條規則和強制它的東西配對，沒有強制機制的規則一眼就看得出來。
- **按需觸發和自動觸發的對比**：[[superpowers|Superpowers]] 的技能會自動觸發，而且是強制的（[[src-superpowers-readme]]）；pstack 這 11 個技能都要手動呼叫。

## 影響的頁面

- 新增：本頁、[[pstack]]
- 更新：[[trust-pyramid]]、[[lint]]、[[agent-skills]]、[[superpowers]]、[[overview]]、[[index]]

## 疑問與後續

- **對照本知識庫（推論）**：`/correct` 的規則表可以直接套在 `CLAUDE.md` 上：逐條列出規則，標出由 `lint.py`、pre-commit hook 或「只靠文字」執行。`/no-prose` 的三類分法也能用來盤點 `CLAUDE.md`，看哪些規則已被 `lint.py` 強制、可以從文字裡刪掉或縮短。這會動到 `CLAUDE.md`，要先經使用者同意。
- `/no-prose` 的盲測消融要跑三組、各三次，成本不低。對一個個人知識庫值不值得做？
- 手動呼叫的技能要靠使用者記得輸入指令，自動觸發的技能要靠模型判斷時機。哪一種比較可靠，目前沒有來源比較。

## 原文連結

本頁 11 個技能在 GitHub（commit `0a7e681`）上的原文。原始檔裡少數相對連結（例如 `../poteto-mode/playbooks/eval.md`）在本知識庫點不開，完整對照見 [[src-pstack-readme-guide]] 的「原文連結」。

- [/correct](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/correct/SKILL.md)
- [/architect](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/architect/SKILL.md)
- [/principle-encode-lessons-in-structure](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)
- [/no-prose](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/no-prose/SKILL.md)
- [/no-comments](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/no-comments/SKILL.md)
- [/create-verification-skill](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/create-verification-skill/SKILL.md)
- [/recall](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/recall/SKILL.md)
- [/sharpen](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/sharpen/SKILL.md)
- [/in-your-own-words](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/in-your-own-words/SKILL.md)
- [/poteto-mode](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/SKILL.md)
- [/statechart](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/statechart/SKILL.md)
- 原始檔另外連到的附屬檔：[poteto-mode/playbooks/eval.md](https://github.com/cursor/plugins/blob/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/poteto-mode/playbooks/eval.md) · [create-verification-skill/references/feature-map-example](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack/skills/create-verification-skill/references/feature-map-example)
