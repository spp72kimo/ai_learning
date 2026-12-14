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
上午11:12

在 Git 協作開發中，PR 是 **Pull** Request（拉取請求／提取要求）的縮寫 。它並不是 Git 本地的指令，而是由 GitHub、Bitbucket 等遠端託管平台提供的協作機制，讓開發者申請將自己分支的程式碼變更，經過審查後合併（Merge）到目標分支（例如 `main`）中 。docs.github+3

## PR 的運作流程

在團隊開發或開源專案中，發起一個 PR 通常包含以下步驟：

1. 從主分支切出一個新的開發分支（或在開源專案中先 Fork 專案到自己帳號下） 。ithelp.ithome+1
2. 在新分支上完成程式碼修改並提交（Commit），接著推送（Push）到遠端儲存庫 。 [ithelp.ithome](https://ithelp.ithome.com.tw/articles/10339487)
3. 在平台介面上建立 PR，說明修改內容與目的，請求維護者或隊友把這份變更「拉（Pull）」進目標分支 。gitbook+1
4. 團隊成員在 PR 頁面檢視程式碼差異（Diff）、留言討論，並等待自動化測試通過 。docs.github+1
5. 審查通過後，由具備權限的人員按下合併，將變更正式納入目標分支 。 [csdn](https://blog.csdn.net/Supreme7/article/details/136813376)

## 為什麼需要透過 PR

PR 的本質就像是程式碼的「送簽審核」機制，能為專案帶來幾個實務上的好處 ： [foreverwebs](https://foreverwebs.com/blog/what-is-git-version-control-guide-2026)

- 程式碼審查（Code Review）：在正式合併前，讓其他工程師檢查邏輯、風格與潛在錯誤，確保程式碼品質 。csdn+1
- 自動化把關：實務上常會搭配 CI/CD 流程，在開出 PR 時自動跑單元測試或靜態檢查，沒通過就不允許合併 。 [csdn](https://blog.csdn.net/Supreme7/article/details/136813376)
- 權限與分支保護：避免所有人都能直接推送變更到正式分支，降低誤改或破壞線上版本的風險 。doggy8088.github+1
- 保留討論脈絡：PR 頁面會集中保存該次變更的提交紀錄、討論留言與審查結果，方便日後追蹤為什麼當初要這樣改 。docs.github+1

## PR 與 MR 的差別

在不同平台上，這個功能有兩種常見稱呼，但概念完全相同 ：ithelp.ithome+1

| 簡稱 | 全稱 | 常見平台 | 語意視角 |
| --- | --- | --- | --- |
| PR | Pull Request | GitHub、Bitbucket [juejin](https://juejin.cn/post/7431120747877351464) | 請目標專案「拉取」我的變更 [doggy8088.github](https://doggy8088.github.io/Learn-Git-in-30-days/zh-tw/28.html) |
| MR | Merge Request | GitLab [hackmd](https://hackmd.io/@9YAtszqXS2OLNZOrLY_-Jg/git_gitBasic) | 請目標專案「合併」我的分支 ithelp.ithome+1 |

[ithelp.ithome](https://ithelp.ithome.com.tw/articles/10339487)

[一起來學 Git 吧！ (29) - 使用 GitHub - Pull Requests (PR) - iT 邦...前言 在 版控的類別 一文中，曾經有聊到「分散式版控系統」無法針對開發人員進行權限控管，因為所有人在地端都會擁有一個「完整的」儲存庫。 當時曾經很隱晦的說，這個缺點其實有辦法克服，而克服的方式就是本文...](https://ithelp.ithome.com.tw/articles/10339487)

[gitcode](https://docs.gitcode.com/docs/help/home/org_project/pullrequests/pr-introduction)

[Pull Request是什么？ - AtomGit 帮助文档PR 是 Pull Request 的缩写，意为“拉取请求”。它是一种提交代码变更的协作方式，广泛应用于团队开发和开源项目中。通过 PR，开发者可以将自己完成的代码修改提交给代码库的维护者，申请将这些更改合并到目标分支中。](https://docs.gitcode.com/docs/help/home/org_project/pullrequests/pr-introduction)

[juejin](https://juejin.cn/post/7431120747877351464)

[git 中pr 和mr的区别在Git中，PR（Pull Request）和MR（Merge Request）是版本控制系统（主要是Git）的功能，用于代码审查和合并代码。以下是两者的详细对比： 一、定义与用途 PR（Pull R](https://juejin.cn/post/7431120747877351464)

[docs.github](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)

[About pull requests - GitHub DocsUse pull requests to propose, discuss, and merge changes on GitHub.](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)

[ithelp.ithome](https://ithelp.ithome.com.tw/articles/10283674)

[【Git】 發PR 是什麼？ - iT 邦幫忙::一起幫忙解決難題，拯救IT 人的一天第一次遇到發PR，原來就是檔案修改後，發通知請原作來拉回去（Pull）的請求（Request） 1.先複製（Fork）一份原作的專案到你自己的 GitHub 帳號底下。2.因為這個複製回來的專案已經在...](https://ithelp.ithome.com.tw/articles/10283674)

[gitbook](https://gitbook.tw/chapters/github/pull-request)

[與其它開發者的互動- 使用Pull Request（PR）最白話、最深入淺出的 Git 教學，教您使用 Git 指令及圖形介面工具，建立正確的使用觀念，並使用 GitHub 與其它人一起共同協作](https://gitbook.tw/chapters/github/pull-request)

[doggy8088.github](https://doggy8088.github.io/Learn-Git-in-30-days/zh-tw/28.html)

[第 28 天：了解 GitHub 的 fork 與 pull request 版控流程 · 30 天精通 Git 版本控管第 28 天：了解 GitHub 的 fork 與 pull request 版控流程 — 30 天精通 Git 版本控管，作者：黃保翕 (Will 保哥)，2013 第 6 屆 iT 邦幫忙鐵人賽年度大獎作品，共有四種語言版本。](https://doggy8088.github.io/Learn-Git-in-30-days/zh-tw/28.html)

[csdn](https://blog.csdn.net/Supreme7/article/details/136813376)

[【Git】PR是啥？一篇文章学会Pull Request到底是干嘛的文章浏览阅读2.1w次，点赞82次，收藏79次。PullRequest是Git和GitHub中的重要协作工具，用于开源项目中代码贡献。它提供了一种审核机制，确保代码质量，通过Fork、本地分支修改、Commit和Push流程，以及可能的代码合并与更新，促进了团队合作和项目发展。](https://blog.csdn.net/Supreme7/article/details/136813376)

[foreverwebs](https://foreverwebs.com/blog/what-is-git-version-control-guide-2026)

[Git 是什麼？非工程師也能懂的版本控制入門指南Git 就像 Google Docs 的版本紀錄，但專為程式碼設計。用白話文解釋 Git 核心概念、Git vs GitHub 差異、對專案管理的影響。](https://foreverwebs.com/blog/what-is-git-version-control-guide-2026)

[hackmd](https://hackmd.io/@9YAtszqXS2OLNZOrLY_-Jg/git_gitBasic)

[Git筆記–Git 入門Git筆記–Git入門](https://hackmd.io/@9YAtszqXS2OLNZOrLY_-Jg/git_gitBasic)