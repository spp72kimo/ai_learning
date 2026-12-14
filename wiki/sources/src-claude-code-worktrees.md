---
title: Claude Code 官方文件：用 worktree 平行執行工作階段
type: source
source_type: article
author: Anthropic（Claude Code 官方文件）
raw: raw/2026-12-14-claude-code-worktrees.md
tags: [claude-code, git, git-worktree, AI 代理, 官方文件]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# Claude Code 官方文件：用 worktree 平行執行工作階段

> **可信度註記**：一手來源，是 [[claude-code|Claude Code]] 官方文件的 Worktrees 頁（`https://code.claude.com/docs/en/worktrees`），2026-12-14 下載 markdown 版本。文件裡的版本號（v2.1.212 到 v2.1.302）說明它會隨版本更新，日後行為可能改變。

## 一句話總結

`claude --worktree <名稱>` 會在 `.claude/worktrees/<名稱>/` 建一個 [[git-worktree|git worktree]]、開新分支 `worktree-<名稱>`，讓 Claude 在裡面工作，並阻擋它改到主 checkout。互動式工作階段結束時，乾淨的 worktree 自動刪除，有變更的則詢問你要保留還是刪除；子代理和背景工作階段的 worktree 由定期清理移除。

## 重點

1. **怎麼開**：`claude --worktree feature-auth`（或 `-w`）。不給名稱就自動產生，例如 `bright-running-fox`。另開一個終端機用不同名稱再跑一次，就是第二個隔離的工作階段。也可以在對話中請 Claude「work in a worktree」，它用 `EnterWorktree` 工具建立。
2. **建在哪**：預設在 repo 根目錄的 `.claude/worktrees/<名稱>/`，分支叫 `worktree-<名稱>`。文件建議把 `.claude/worktrees/` 加進 `.gitignore`，否則主 checkout 會看到一堆未追蹤檔案。要放到別處，得用 `WorktreeCreate` hook 取代預設邏輯，或自己用 `git worktree add` 建好再進去跑 `claude`。
3. **從哪個分支開**：預設 `worktree.baseRef: "fresh"`，從遠端預設分支（通常是 `main`）開，超過 24 小時沒 fetch 就先 fetch（最多 5 秒）。設成 `"head"` 則從目前本地 `HEAD` 開，會帶著沒推上去的 commit。也可以 `claude --worktree "#1234"` 直接從某個 PR／MR 開，建在 `.claude/worktrees/pr-1234`。
4. **結束時會不會自動清掉（互動式）**：離開時 Claude 會檢查變更、未追蹤檔案、子模組裡未提交的修改和新 commit：
   - 乾淨、而且是未命名的工作階段 → 自動刪除 worktree 和分支。命名過的工作階段會先問。
   - 有工作在裡面 → 問你保留或刪除。刪除會連同分支和裡面的工作一起刪掉。
   - 另一個工作階段還在用 → 保留。
   - 無法確認狀態 → 一律詢問，不會自動刪。
   - **gitignored 檔案（例如 `.env`）不算「有工作」**，所以可能在離開時一起被刪掉，要先複製出來。
5. **非互動（`-p`）不會清**：沒有離開時的提示，所以 worktree 留在原地，而且保持建立時加的 lock。要手動 `git worktree unlock` 再 `git worktree remove`。
6. **子代理與背景工作階段**：子代理可以用 `isolation: worktree` 各開一個 worktree。子代理結束時若乾淨就馬上刪；有變更就留著，等定期清理（sweep）在超過 `cleanupPeriodDays` 後移除。仍有未提交、未推送的工作時，sweep 也不會刪。
7. **隔離怎麼強制**：在 worktree 裡時，Claude Code 會擋下寫到主 checkout 的 `Edit`／`Write`、工作目錄落在主 checkout 的指令，以及從指令文字看得出會把 git 導向主 checkout 的寫法（`git -C`、`GIT_DIR` 等）。文件也坦承漏洞：用 `cp`、shell 重新導向，或在腳本裡算出路徑，就檢查不到，這時只能靠權限與沙箱設定。
8. **`.worktreeinclude`**：worktree 是全新的 checkout，`.env` 之類的 gitignored 檔案不在裡面。在專案根目錄放 `.worktreeinclude`（`.gitignore` 語法），符合規則**且**被 gitignore 的檔案會在建立時自動複製過去。
9. **和主 checkout 共用的東西**：`.git` 目錄、專案範圍的外掛、權限核准（選「不再詢問」會存到主 checkout 的 `.claude/settings.local.json`，但 Windows 上會留在該 worktree）、主 checkout 中未被追蹤的 skills／agents／commands。
10. **hook 路徑不跟著走**：進入 worktree 後，`${CLAUDE_PROJECT_DIR}` 仍指向工作階段啟動的目錄；hook 要拿 worktree 路徑，得讀輸入 JSON 的 `cwd`。

## 值得注意的主張

- **回答了上一篇的提醒**：[[src-what-is-git-worktree]] 說新 worktree 不會帶 `.env`、`node_modules`。官方文件確認這點，並給出 Claude Code 的解法 `.worktreeinclude`。但它也指出反方向的風險：gitignored 檔案在離開時不算「有工作」，會跟著 worktree 一起被刪（[[src-claude-code-worktrees]]）。
- **「自動清掉」有條件**：只有「互動式＋乾淨＋未命名」會不問就刪。`-p` 模式完全不清，子代理與背景工作階段要等 sweep。所以長期跑自動化的話，`.claude/worktrees/` 可能累積殘留（推論）。
- **隔離是盡力而為，不是保證**：文件明列 `cp`、重新導向、腳本內路徑都繞得過檢查。這和[[trust-pyramid|信任金字塔]]的思路一致：確定性檢查只能擋住它「看得出來」的錯，其餘還要靠權限、沙箱等其他層（推論）。
- **從 PR 開 worktree**：`--worktree "#1234"` 把 [[pull-request|PR]] 和 worktree 直接串起來，方便在本地審查別人的 PR，對應上一篇說的「本地審查與測試」情境（推論）。

## 影響的頁面

- 新增：本頁、[[claude-code]]
- 更新：[[git-worktree]]（新增「Claude Code 的 --worktree 模式」一節；更新「未追蹤檔案」的注意事項與未解問題）、[[src-what-is-git-worktree]]（疑問與後續標註已有答案）、[[superpowers]]（首次提到 Claude Code 處加連結）、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 本知識庫 `.gitignore` 目前沒有 `.claude/worktrees/`。如果之後在這裡用 `--worktree`，要不要加上？（建議加，依文件的 TIP。）
- 本知識庫的 `pre-commit` hook 在 worktree 裡會不會生效？文件只說 `.git` 目錄共用，沒有直接談 git hooks。（推論：`core.hooksPath` 存在共用的 `.git/config`，而 `scripts/hooks` 是相對路徑、會在每個 worktree 裡被 checkout，應該會生效，但仍未實測。）
- 文件提到的子代理（Subagents）、跨工作階段訊息（cross-session messaging）、代理團隊（Agent teams）是平行執行 Claude 的其他方式，可以 ingest 對照頁 *Run agents in parallel*。（2026-12-14 已 ingest，見 [[src-claude-code-parallel-agents]]。）
