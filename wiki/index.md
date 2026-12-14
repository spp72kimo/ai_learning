---
title: 索引
type: overview
created: 2026-12-12
updated: 2026-12-14
---

# 索引

> 最後更新：2026-12-14 ｜ 頁面總數：60（不含 index、log）

## 概述

- [[overview|知識庫綜述]]：目前知識庫的核心論點與開放問題

## 來源

- [[src-agent-mistakes-into-checks|一個月 3,000 個 PR 的前提：Lauren Tan 把 agent 的錯誤變成檢查]]：部落格整理 Lauren Tan 的演講；信任金字塔，先改設計與檢查、最後才寫文字規則；查證三個爆紅數字的前提（加入：2026-12-14）
- [[src-all-code-is-slop-talk|All Code Is Slop (Except Mine)：Lauren Tan 演講官方逐字稿]]：一手來源；倒金字塔、Dune 框架禁 useEffect 與跨程序 import、禁 99% 註解改寫 lint、驗證工具（feature map、TLA+、Lean）、先內層再外層（加入：2026-12-14）
- [[src-claude-code-batch-command|Claude Code 的 /batch 是什麼（Perplexity 回答）]]：Perplexity 的 AI 回答；`/batch` 拆成 5～30 單元、核准後各開背景子代理與 worktree，測試後自動開 PR（加入：2026-12-14）
- [[src-claude-code-parallel-agents|Claude Code 官方文件：平行執行代理（Run agents in parallel）]]：一手文件；子代理、agent view、代理團隊、dynamic workflows、projects 五種方式，依誰協調、要否溝通、是否改同檔案來選（加入：2026-12-14）
- [[src-claude-code-worktrees|Claude Code 官方文件：用 worktree 平行執行工作階段]]：一手文件；`--worktree` 建在 `.claude/worktrees/`，互動式結束時乾淨就自動刪、有變更會詢問，`-p` 不清；`.worktreeinclude` 複製 .env（加入：2026-12-14）
- [[src-llm-wiki-idea|LLM Wiki 構想文件]]：用 LLM 持續維護 markdown wiki，取代每次重新檢索的 RAG（加入：2026-12-12）
- [[src-mixtral-of-experts|Mixtral of Experts（Mixtral 論文）]]：Mistral AI 一手論文；8 選 2、47B／13B、追平 Llama 2 70B，路由分析發現專家不依主題分工（加入：2026-12-14）
- [[src-nemo-mixtral|NVIDIA NeMo 使用手冊：Mixtral]]：Mixtral-8x7B／8x22B 的發布時間、8 選 2 路由、141B／39B 參數，及 NeMo 訓練範本（加入：2026-12-14）
- [[src-poteto-comments-to-lint|「少寫註解，多寫 lint」是什麼意思（Perplexity 回答）]]：Perplexity 的 AI 回答（三手）；agent 用 setTimeout 掩蓋時序問題再寫註解辯護，下一個 agent 照抄；改用 lint 擋下並在錯誤訊息寫修法（加入：2026-12-14）
- [[src-poteto-fyi-sources|poteto.fyi 來源總表：Lauren Tan 的文章、演講與貼文清單]]：非官方索引；8 篇 X 長文、10 場訪談演講、39 則貼文、pstack、推薦書，整理成可打勾的待研究清單（加入：2026-12-14）
- [[src-pstack-readme-guide|pstack README 與官方 Guide]]：一手文件；/poteto-mode 入口與 22 本 playbook、好提示詞五元素、驗證是核心、整晚自主執行的條件、/correct 四級修法且人工審查不在清單上、Claude Code 對照（加入：2026-12-14）
- [[src-pstack-skills-selected|pstack 選讀技能（11 個 SKILL.md）]]：一手技能原文；/correct 規則表與棘輪式 lint、/no-prose 盲測刪減文字規則、驗證技能、poteto-mode 的自主與坦率規則；全部手動呼叫（加入：2026-12-14）
- [[src-superpowers-announcement|Superpowers 首發文章]]：作者說明技能才是重點，技能可自我生成、用壓力情境測試、運用說服原則（加入：2026-12-12）
- [[src-superpowers-brainstorming-skill|Superpowers 的 brainstorming 技能]]：動手前釐清需求的規則，小事直接做、設計核准前不准建造（加入：2026-12-12）
- [[src-superpowers-rave-review|Superpowers 好評評測（Evan Schwartz）]]：第三方使用心得，附 HN 反面意見，無數據（加入：2026-12-12）
- [[src-superpowers-readme|Superpowers README]]：AI 程式代理的技能框架，用強制流程做規格、計畫、TDD 與審查（加入：2026-12-12）
- [[src-superpowers-tdd-skill|Superpowers 的 test-driven-development 技能]]：沒有先失敗的測試就不准寫程式碼，預先反駁藉口（加入：2026-12-12）
- [[src-tdd-vs-sdd|甚麼是 TDD 和 SDD？]]：Perplexity 的 AI 回答，比較測試驅動與規格驅動開發，兩者可疊加（加入：2026-12-12）
- [[src-trust-inverse-pyramid-post|信任 agent 的反金字塔：Lauren Tan 的 X 貼文]]：一手來源，信任金字塔最早的版本；程式碼庫→靜態分析→文字→人工審查，人工審查「最難擴大規模」；貼文本身是給 agent 的提示詞（加入：2026-12-14）
- [[src-what-is-git-worktree|git worktree 是什麼（Perplexity 回答）]]：Perplexity 的 AI 回答，一個 repo 開多個工作目錄、共用 .git；適合緊急修復與平行跑多個 AI agent（加入：2026-12-14）
- [[src-what-is-lint|编程时说的lint是什么]]：Worktile 社群問答，解釋 lint 是靜態程式碼分析，起源、規則自訂與常見工具（加入：2026-12-14）
- [[src-what-is-moe|AI 領域裡面，甚麼事MoE?]]：Perplexity 的 AI 回答，解釋 MoE 的稀疏激活、專家與門控網路，以及「算力省、記憶體沒省」（加入：2026-12-14）
- [[src-what-is-pull-request|git 版控裡面，甚麼是 PR？（Perplexity 回答）]]：Perplexity 的 AI 回答，PR 是託管平台的合併審查機制，搭配 CI 把關；GitLab 稱 MR（加入：2026-12-14）
- [[src-what-is-sparsity|稀疏性（Sparse）是什麼（Perplexity 回答）]]：Perplexity 的 AI 回答，區分權重稀疏（剪枝）與激活稀疏（MoE），以及結構化稀疏的硬體限制（加入：2026-12-14）

## 實體

- [[claude-code|Claude Code]]：Anthropic 的 AI 程式代理工具；內建 `--worktree` 與五種平行代理方式，也是 Superpowers 與本知識庫的宿主
- [[cursor|Cursor]]：AI 輔助開發工具，桌面版是 Electron 應用程式；Lauren Tan 信任金字塔的主要反例出處，有雲端 agent 與專案
- [[dataview|Dataview]]：對 frontmatter 下查詢的 Obsidian 外掛
- [[deepseek|DeepSeek]]：採用 MoE 架構的大型語言模型系列，總參數 6710 億、激活 370 億（引用摘要）
- [[lauren-tan|Lauren Tan]]：SpaceXSI 首席工程師、Grok Bot 團隊成員，網路代號 poteto，pstack 作者；提出信任金字塔；自述一個月 3,000 個 PR；與 Cursor 的時間線待確認
- [[marp|Marp]]：用 markdown 寫投影片的格式
- [[mixtral|Mixtral]]：Mistral AI 的開源 SMoE 模型；8x7B 為 47B／13B、表現追平 Llama 2 70B，8x22B 為 141B／39B
- [[obsidian|Obsidian]]：瀏覽 wiki 的 markdown 筆記軟體，graph view 看結構
- [[obsidian-web-clipper|Obsidian Web Clipper]]：把網頁存成 markdown 的瀏覽器擴充功能
- [[pstack|pstack]]：Lauren Tan 的開源代理技能外掛（Cursor 為主，也支援 Claude Code）；/poteto-mode 入口、以驗證為核心、無規劃技能、技能手動呼叫；把信任金字塔做成 /correct、/no-prose
- [[qmd|qmd]]：本地 markdown 混合搜尋引擎，wiki 變大時再用
- [[superpowers|Superpowers]]：給 AI 程式代理用的開源技能框架與開發方法論；評價正反都有，無數據
- [[vannevar-bush|Vannevar Bush]]：1945 年提出 Memex 的人

## 概念

- [[agent-skills|代理技能（Agent Skills）]]：可自動觸發（Superpowers）或手動呼叫（pstack）的代理工作規則；可自我生成、用壓力情境測試；在信任金字塔中屬於最窄的文字規則層
- [[batch-command|/batch 批次平行改動]]：Claude Code 內建技能，把大改動拆給多個 worktree 裡的子代理，各自測試並開 PR；適合機械式重構與遷移
- [[bdd|行為驅動開發（BDD）]]：用具體情境形成跨角色共識的開發方法（待補頁面）
- [[continuous-integration|持續整合（CI）]]：變更送進共用分支時自動跑建置、測試與 lint；PR 合併前的把關；本知識庫以 pre-commit hook 代替（定義待一手來源）
- [[formal-verification|形式化驗證（Formal Verification）]]：在限定範圍內檢查性質是否在所有情況成立；TLA+ 檢查事件順序、Lean 做證明；agent 讓它變便宜；檢查要先在壞掉的程式上失敗過
- [[git-worktree|git worktree（多工作目錄）]]：同一 repo 同時檢出多個分支到不同資料夾、共用 .git；Superpowers 用它讓 agent 平行工作；Claude Code 的 `--worktree` 建在 `.claude/worktrees/` 並在結束時有條件自動清理
- [[index-and-log|index.md 與 log.md]]：內容目錄與時間軸紀錄兩個導航檔
- [[lint|Lint（靜態程式碼分析）]]：不執行程式就檢查錯誤與規範的工具；本知識庫的 lint.py 借用同一分工；PR 常搭配 CI 自動跑 lint；agent 時代用來固定 agent 反覆犯的錯
- [[llm-wiki|LLM Wiki]]：由 LLM 維護、知識會累積的個人 wiki 模式；三層架構，schema 層類似 SDD 規格
- [[memex|Memex]]：1945 年的私人關聯式知識庫構想，LLM Wiki 的前身
- [[mixture-of-experts|混合專家模型（MoE）]]：門控網路替每個 token 只挑少數專家計算的激活稀疏架構；算力省、記憶體沒省；專家是否依領域分工有矛盾
- [[parallel-agents|平行代理（同時跑多個 AI 代理）]]：Claude Code 的五種平行方式與三個選擇問題；worktree 做檔案隔離，代價是 token 倍增
- [[pull-request|Pull Request（PR，拉取請求）]]：託管平台申請合併分支變更的審查機制，搭配 CI 自動把關；GitLab 稱 MR；agent 大量開 PR 時審查縮小成看驗證產物
- [[rag|檢索增強生成（RAG）]]：查詢時才檢索片段的做法，缺點是沒有累積
- [[sdd|規格驅動開發（SDD）]]：先寫可驗證的規格當契約，AI 時代的藍圖；Superpowers 是工具實例
- [[sparsity|稀疏性（Sparsity）]]：大多數數值為 0 或不參與計算；權重稀疏省記憶體，激活稀疏（MoE）只省算力
- [[subagents|子代理（Subagents）]]：主對話委派的工作者，在自己的 context 做支線任務只回傳摘要；主要用來保護 context，可用 worktree 隔離；Superpowers 用它逐任務實作與檢查
- [[tdd|測試驅動開發（TDD）]]：紅燈→綠燈→重構，先寫測試再寫程式，AI 時代的護欄；Superpowers 把它做成強制技能
- [[trust-pyramid|信任金字塔（把 agent 的錯誤變成檢查）]]：倒金字塔，程式碼設計→確定性檢查→驗證→文字規則（較早的貼文版：程式碼庫→靜態分析→文字→人工審查；pstack 的 /correct：架構→型別與 lint→測試→文件，人工審查不在清單上）；agent 重複犯錯時從上層修起；禁註解改寫 lint，錯誤訊息寫成給 agent 的修法
- [[wiki-operations|Wiki 的三種操作]]：Ingest、Query、Lint 的流程；Lint 名稱借自程式靜態分析

## 分析

- [[2026-12-12-superpowers-evaluation|Superpowers 評估：設計理念、實際規則與外界評價]]：核心是技能而非流程；規則嚴格處在驗證、彈性處在提問；效果尚無評測
- [[2026-12-14-lint-in-this-wiki|本知識庫如何應用 lint]]：lint.py 機械檢查＋LLM 審查兩層，已有 pre-commit hook 與引用檢查；來源忠實度仍靠 LLM 判斷
