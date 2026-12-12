---
title: Superpowers 好評評測（Evan Schwartz）
type: source
source_type: article
author: Evan Schwartz
raw: raw/2026-12-12-superpowers-rave-review.md
tags: [AI 代理, AI 輔助開發, 評測]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers 好評評測（Evan Schwartz）

> **來源說明**：Evan Schwartz 的部落格文章〈A Rave Review of Superpowers (for Claude Code)〉，2026-04-02 發表（https://emschwartz.me/a-rave-review-of-superpowers-for-claude-code/）。原文從網頁 HTML 轉成 markdown 存檔。作者聲明和 [[superpowers|Superpowers]] 的開發者沒有關係。內容是個人使用心得，沒有數據。

## 一句話總結

第三方使用者大力推薦 Superpowers：比原版 Claude Code 更有生產力、做出來的功能更正確，關鍵在於它把規劃拆成「先選方向、再看草案、最後才寫完整文件」的漸進流程。

## 重點

1. **原版的兩個問題**：Claude Code 有時太快開始實作，做法可能對也可能完全錯；計畫模式會寫出好幾頁的計畫，很難審，給了意見又整份重寫（[[src-superpowers-rave-review]]）。
2. **作者理解的流程**：腦力激盪 → 檢視做法與取捨 → 計畫草案 → 設計文件 → 實作計畫 → 實作步驟（[[src-superpowers-rave-review]]）。
3. **漸進式規劃**：先在十幾條重點的草案上達成共識，再寫完整設計文件；這時大方向已經談定，意見會比較細，不會是「整個重寫、換方向」（[[src-superpowers-rave-review]]）。
4. **計畫是 repo 裡的 markdown 檔**：可以用自己的編輯器閱讀、註解、修改。作者的朋友說這比 Claude Code 原本審計畫的介面更有掌控感（[[src-superpowers-rave-review]]）。
5. **列出做法與取捨很有幫助**：在進入細節前先比較不同做法（[[src-superpowers-rave-review]]）。
6. **實作**：核准設計文件後寫實作計畫並對照設計文件審查；再核准後派子代理實作各部分，自動對照計畫審查（[[src-superpowers-rave-review]]）。
7. **延伸到其他領域**：作者認為學術研究者也需要類似的結構化流程外掛（[[src-superpowers-rave-review]]）。

## 值得注意的主張

- 「Using Claude Code with Superpowers is so much more productive and the features it builds are so much more correct than with stock Claude Code.」：沒有附數據或比較方法，是主觀感受。
- 作者描述的流程每個階段都需要人核准，和 README「代理可以自主工作幾小時」的形象不完全一樣：自主的部分是在核准實作計畫之後（推論）。

## Hacker News 上的反面意見

這篇文章在 Hacker News 有討論串（https://news.ycombinator.com/item?id=47623101）。討論串沒有存進 `raw/`，以下是 2026-12-12 讀取時的整理，可信度低於本頁其他內容：

- 有人認為用了 Superpowers 後 Claude 反而犯更多錯：「It's still the same Claude.」
- 有人覺得規格和計畫分兩步多餘，模型看完規格就能直接寫；文章作者在討論串裡也承認，常常讀完設計文件就叫它直接開始。
- 有人偏好親自參與、用比 Superpowers 更小的步驟工作；也有人質疑它比較適合沒有帶開發團隊經驗的人。
- 有人批評它在 Codex、OpenCode 的安裝方式像「curl | bash 再加上 LLM」。
- 文章和討論串都沒有提供數據或評測。

## 影響的頁面

- 新增：本頁
- 更新：[[superpowers]]、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 目前找不到比較 Superpowers 和原版 Claude Code 的系統性評測。
- 整理網站說最常見的批評是「臃腫」和「小任務過度設計」，但無法查證，沒有收錄。
- 作者提到的 visual design 技能（用本機伺服器做 UI 雛型）還沒讀。
