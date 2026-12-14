---
title: "git 版控裡面，甚麼是 PR ?"
source: "https://www.perplexity.ai/session/9a59d027-0d26-4005-994e-c3310fe37b36"
author:
published:
created: 2026-12-14
description: "Perplexity is a free AI-powered answer engine that provides accurate, trusted, and real-time answers to any question."
tags:
  - "clippings"
---
`git worktree` 是 Git 內建的功能，能讓你在同一個本地儲存庫（Repository）下，同時建立多個獨立的 **工作目錄**（Working Tree） 。每個目錄可以檢出不同的分支、保有各自的修改與暫存狀態，且所有目錄共用同一份 `.git` 版本資料，不需重複 `git clone` 佔用空間 。git-scm+2

## 常見使用情境

在傳統流程中，開發到一半若要切換任務，通常得先 `git stash` 暫存或做一個半成品 commit 再切換分支；使用 worktree 則能直接多開一個資料夾平行作業 ：ithelp.ithome+1

- 緊急修復線上問題：正在開發新功能時，直接另開一個目錄切到 `hotfix` 分支修 Bug，完全不影響原本的開發狀態 。miniasp+1

- 平行執行多個 AI Agent：同時開啟多個 AI 開發工具（例如 Claude Code 的 `--worktree` 模式），讓每個 Agent 在獨立的資料夾與分支中各自寫程式或補測試，避免檔案互相覆蓋 。codegym+1

- 本地審查與測試：拉取隊友的分支到獨立目錄進行 Code Review 或執行耗時的測試，同時在原目錄繼續寫程式 。hackmd+1

## 常用指令一覽

| 指令 | 說明 |
| --- | --- |
| `git worktree add <路徑> <分支>` | 在指定路徑建立新工作目錄，並檢出既有分支 git-scm+1 |
| `git worktree add -b <新分支> <路徑> <基準分支>` | 基於指定分支建立新分支，並同步開出工作目錄 miniasp+1 |
| `git worktree add --detach <路徑>` | 建立不綁定分支的臨時目錄，適合單純看舊版本或做實驗 git-scm+1 |
| `git worktree list` | 列出目前所有由該儲存庫管理的工作目錄與對應分支 [ithelp.ithome](https://ithelp.ithome.com.tw/articles/10396608) |
| `git worktree remove <路徑>` | 移除不再需要的工作目錄 [ithelp.ithome](https://ithelp.ithome.com.tw/articles/10396608) |
| `git worktree prune` | 清理已手動刪除資料夾後殘留的 worktree 紀錄 [ithelp.ithome](https://ithelp.ithome.com.tw/articles/10396608) |

舉例來說，若你在 `~/projects/my-app` 正在開發新功能，突然需要從 `main` 切分支修 Bug，只需執行：

```
git worktree add -b hotfix/login ../my-app-hotfix main
```

這會在上一層建立 `my-app-hotfix` 資料夾並切好新分支，你直接 `cd ../my-app-hotfix` 就能獨立修改、提交與推送 。miniasp+1

## 使用注意事項

- 同一分支不可重複檢出：Git 預設會阻止你在兩個不同的 worktree 中同時檢出同一個分支，以避免狀態衝突 。[gitexplorer](https://gitexplorer.com/guides/linked-worktrees/)

- 共用儲存庫而非獨立備份：所有 worktree 共享同一份 `.git` 歷史紀錄與分支資訊，刪除分支或操作紀錄會同步反映在整個儲存庫中 。miniasp+1

- 相依套件各自獨立：未被 Git 追蹤的檔案（如 `.env`、`node_modules` 或虛擬環境）不會自動複製過去，新開的 worktree 通常需要重新安裝套件才能執行專案 。[skillsdirectory](https://www.skillsdirectory.com/skills/vikisingh23-git-worktrees)

![](https://www.google.com/s2/favicons?sz=128&domain=blog.miniasp.com)

![](https://www.google.com/s2/favicons?sz=128&domain=ithelp.ithome.com.tw)

![](https://www.google.com/s2/favicons?sz=128&domain=git-scm.com)

請用清楚易懂的方式，讓我理解 git worktree

你可以把一個 Git 專案想像成一間辦公室：裡面的 `.git` 是 **檔案櫃**（存著所有歷史紀錄和分支），而你平常寫程式的資料夾就是你的「辦公桌」。平常你只有一張辦公桌，每次要換任務都得先把桌上的東西全收起來；`git worktree` 則是讓你直接多搬幾張辦公桌出來，每張桌上攤開不同的分支同時工作，但大家依然共用同一個檔案櫃。

## 沒有 worktree 時的麻煩

假設你正在 `feature/search` 分支開發搜尋功能，程式改到一半、還沒寫完，這時主管突然說線上登入功能壞了，要你馬上修。

- 傳統做法：你必須先用 `git stash` 把桌上的半成品收進抽屜，再切去 `main` 開新分支修完 Bug，最後再切回原本分支、把抽屜裡的東西倒出來繼續寫，過程很容易打斷思路。

- worktree 做法：你原本的資料夾完全不用動，直接下指令多開一個資料夾切到 `hotfix` 分支。修完、推上去之後，把那個臨時資料夾刪掉，回頭看原本的資料夾，所有未完成的修改都還在原地。

## 電腦裡的資料夾長這樣

用了 `git worktree` 之後，你的硬碟裡看起來會像這樣：

```
projects/
├── my-app/             <-- 原本的桌子（停在 feature/search 分支）
│   ├── .git/           <-- 唯一的檔案櫃（所有歷史紀錄都在這）
│   └── src/
│
└── my-app-hotfix/      <-- 多搬出來的桌子（停在 hotfix/login 分支）
    ├── .git            <-- 只是一個指向 my-app/.git 的捷徑檔案
    └── src/
```

這就是為什麼它比重新 `git clone` 省空間又快：它沒有把整個歷史紀錄重抓一份，只是多開了一個資料夾讓你同時打開另一個分支的檔案。

## 三個核心觀念

- 兩張桌子不能開同一個分支：就像同一份紙本文件不能同時放在兩張桌上修改，Git 會規定每個 worktree 必須對應不同的分支。

- 寫完一樣正常版控：你在新資料夾裡做的 `git commit` 或 `git push`，都會直接存回同一個檔案櫃，所以原本的資料夾也能馬上看到你剛推上去的新分支或紀錄。

- 任務結束就把桌子收掉：修完 Bug 或測完功能後，只要執行 `git worktree remove` 就能把多開的資料夾清乾淨，分支本身和提交紀錄不會消失。