---
title: 形式化驗證（Formal Verification）
type: concept
tags: [AI 代理, AI 輔助開發, 測試, 驗證]
sources: ["[[src-all-code-is-slop-talk]]", "[[src-trust-inverse-pyramid-post]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 形式化驗證（Formal Verification）

## 定義

用模型檢查器（model checker）或證明工具，在一個明確的範圍內檢查程式或設計的某個性質是否**在所有情況下**都成立，而不只是測試想得到的那些情況。[[pstack]] 的 Guide 說：測試檢查的是有人想到要寫的案例；形式化驗證檢查一個關鍵性質，例如「同一個工作永遠不會同時跑兩次」，在限定範圍內的每一種情況（[[src-pstack-readme-guide]]）。

## 重點

- **適用的地方**：測試很難碰到的情境，例如兩次重試重疊、鎖在寫入途中過期、狀態變化亂序抵達。並行、重試、狀態機、解析器這類 bug 代價高的程式碼最值得做（[[src-pstack-readme-guide]]）。
- **工具依問題來選**：
  - 事件能不能以壞的順序發生：用模型檢查器檢查設計的小模型，預設用 TLA+。
  - 程式對每個輸入是否都正確：用能直接在程式碼上跑的驗證器。
  - 性質在任何規模都要成立：可能需要證明，例如 Lean 4。
  - 沒有適用的驗證器時，就用自動產生的輸入去測真正的程式碼，不要手寫一個函式模型來代替。

  以上是 pstack Guide 的分類（[[src-pstack-readme-guide]]）。
- **實際案例**：[[lauren-tan|Lauren Tan]] 的團隊用 TLA+ 對跨裝置、跨平台通知這類主要使用者流程做模型檢查，用 Lean 證明自製的虛擬化函式庫不會閃爍或抖動。她說已經找到不少 bug，但「不是萬靈丹」，只是 agent 環境裡多一層工具（[[src-all-code-is-slop-talk]]）。
- **以前太貴，agent 讓它變便宜**：她說這些都不是新技術，只是以前難懂、難寫、難維護，成本太高；agent 把成本大幅降低，她稱之為「軟體測試與驗證的黃金時代」（[[src-all-code-is-slop-talk]]）。
- **也用來確認 agent 懂不懂意圖**：形式化驗證能幫人推敲產品該怎麼運作，也能檢查 agent 有沒有理解目標（[[src-all-code-is-slop-talk]]）。pstack 的 `/statechart` 把 TLA+ 模型畫成操作者看得懂的狀態圖，給負責這個行為的 PM 或設計師看（[[src-pstack-readme-guide]]）。
- **沒看過失敗的檢查不算數**：`/create-formal-verification-skill` 要先讓性質在故意弄壞的程式碼上失敗一次，才交出檢查（[[src-pstack-readme-guide]]）。`/statechart` 找到的每條 bug 路徑，都要在真的程式碼上重現；重現不出來時，先假設是模型錯了（[[src-pstack-skills-selected]]）。
- **通過只代表模型或範圍內成立**：通過涵蓋的是模型或限定的範圍，不是整個系統。程式改了、檢查卻沒跟著更新，就可能對著已經不存在的程式碼一直通過，所以需要 `/maintain-formal-verification-skill` 定期對齊（[[src-pstack-readme-guide]]）。

## 與其他概念的關係

- [[trust-pyramid|信任金字塔]]：在演講版裡，形式化驗證和執行期驗證同屬「驗證」層（[[src-all-code-is-slop-talk]]）；在 2026-10-16 的貼文版裡，TLA+ 被放進「靜態分析」層，和 lint、測試並列（[[src-trust-inverse-pyramid-post]]）。
- [[tdd|TDD]]：TDD 要求先看到測試失敗；形式化驗證也要求先看到檢查在壞掉的程式上失敗，兩者是同一個原則（推論）。
- [[lint]]：lint 檢查程式的形式，形式化驗證檢查行為的性質，都屬於不靠模型判斷的確定性工具（推論）。
- [[pull-request|Pull Request]]：Lauren Tan 的團隊審查 PR 時，看的是 agent 交出的影片、截圖、圖表和形式化驗證結果（[[src-all-code-is-slop-talk]]）。
- 性質測試（property-based testing）：她的團隊也用 Bombadil 函式庫對 UI 做性質測試，已抓到幾個 UI bug（[[src-all-code-is-slop-talk]]）。它用大量產生的輸入檢查性質，不是窮舉證明，嚴格來說不算形式化驗證（推論）。

## 矛盾與未解問題

- **它屬於金字塔的哪一層**：貼文版放在靜態分析層（[[src-trust-inverse-pyramid-post]]），演講版放在驗證層（[[src-all-code-is-slop-talk]]）。兩者不一定衝突：TLA+ 模型檢查不必執行產品程式，性質上接近靜態檢查；但它的目的是驗證行為（推論）。
- 目前的來源都出自 Lauren Tan 和 pstack，還沒有 TLA+ 或 Lean 的官方文件，也沒有其他團隊的經驗。
- 成本有多低才划算？演講只說「找到不少 bug」，沒有給數字（[[src-all-code-is-slop-talk]]）。

## 來源

- [[src-all-code-is-slop-talk]]（一手：演講逐字稿）
- [[src-trust-inverse-pyramid-post]]（一手：X 貼文）
- [[src-pstack-readme-guide]]（一手：pstack Guide）
- [[src-pstack-skills-selected]]（一手：pstack 技能原文）
