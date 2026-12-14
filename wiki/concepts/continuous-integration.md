---
title: 持續整合（CI）
type: concept
tags: [程式開發, 版本控制, 自動化, lint]
sources: ["[[src-what-is-pull-request]]", "[[src-what-is-lint]]", "[[src-poteto-comments-to-lint]]", "[[src-claude-code-batch-command]]"]
created: 2026-12-14
updated: 2026-12-14
---

# 持續整合（CI）

## 定義

持續整合（Continuous Integration，CI）是在程式碼變更送進共用分支時，自動執行建置、測試和靜態檢查的流程（推論，依一般知識；本知識庫目前沒有專門定義 CI 的來源）。常和持續交付／部署（Continuous Delivery／Deployment，CD）合稱 CI/CD。

現有來源都只在談別的主題時順帶提到 CI：開 [[pull-request|PR]] 時自動跑單元測試或靜態檢查，沒通過就不允許合併（[[src-what-is-pull-request]]）；把 [[lint]] 整合進編譯或 CI，及早發現問題（[[src-what-is-lint]]）。

## 重點

- **合併前的自動把關**：實務上常讓 PR 搭配 CI/CD 流程，開 PR 時自動跑單元測試或靜態檢查，沒通過就不能合併（[[src-what-is-pull-request]]）。
- **lint 的執行時機之一**：lint 可以在編譯或 CI 時自動執行，不必靠人記得去跑（[[src-what-is-lint]]）。
- **把錯誤訊息回傳給 agent**：在 AI 代理的開發流程裡，agent 想用權宜寫法時，CI 或本機 lint 會擋下來，並把錯誤訊息回傳給 agent；agent 過不了檢查，只能回頭修根本原因（[[src-poteto-comments-to-lint]]）。因此 CI 是[[trust-pyramid|信任金字塔]]「確定性檢查」層實際執行的地方（推論）。

### 在本知識庫的對應（推論）

本知識庫沒有 CI，也沒有走 PR，直接 commit 到 `main`。擔任同樣角色的是 `scripts/hooks/pre-commit`：每次 commit 前跑 `scripts/lint.py`，有 ERROR 就擋下。兩者的差別在時機和地點：pre-commit hook 在本機、commit 之前執行，可以被 `--no-verify` 繞過；CI 在伺服器上、合併之前執行，較難繞過（推論）。

## 與其他概念的關係

- [[pull-request|Pull Request（PR）]]：CI 最常掛在 PR 上，作為合併的門檻（[[src-what-is-pull-request]]）。
- [[lint]]：CI 常自動執行的一類檢查（[[src-what-is-lint]]）。
- [[tdd|測試驅動開發（TDD）]]：TDD 寫出的測試，就是 CI 每次自動跑的那些測試（推論）。
- [[trust-pyramid|信任金字塔]]：CI 讓第二層的確定性檢查每次都會執行，不必依賴 agent 或人記得去跑（推論）。
- [[batch-command|/batch]]：`/batch` 讓每個子代理各自跑測試再開 PR（[[src-claude-code-batch-command]]）。一次開出多個 PR 時，合併前的 CI 把關更重要（推論）。

## 矛盾與未解問題

- 目前沒有專門介紹 CI 的來源，本頁的定義屬一般知識。CI 的起源、常見工具（例如 GitHub Actions）、CI 和 CD 的分界，都需要一手來源補上。
- 本知識庫要不要加上 CI（例如用 GitHub Actions 在 push 時跑 `lint.py`）？目前 repo 是否有遠端、是否推送到 GitHub，都還不清楚（推論）。

## 來源

- [[src-what-is-pull-request]]
- [[src-what-is-lint]]
- [[src-poteto-comments-to-lint]]
- [[src-claude-code-batch-command]]
