---
title: 知識庫綜述
type: overview
tags: [綜述]
sources: ["[[src-llm-wiki-idea]]", "[[src-tdd-vs-sdd]]", "[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-superpowers-tdd-skill]]", "[[src-superpowers-brainstorming-skill]]", "[[src-superpowers-rave-review]]", "[[src-what-is-moe]]", "[[src-what-is-lint]]", "[[src-nemo-mixtral]]", "[[src-mixtral-of-experts]]", "[[src-what-is-sparsity]]", "[[src-what-is-pull-request]]", "[[src-agent-mistakes-into-checks]]", "[[src-what-is-git-worktree]]", "[[src-claude-code-worktrees]]", "[[src-claude-code-parallel-agents]]", "[[src-claude-code-batch-command]]", "[[src-poteto-comments-to-lint]]", "[[src-all-code-is-slop-talk]]", "[[src-poteto-fyi-sources]]", "[[src-trust-inverse-pyramid-post]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-12
updated: 2026-12-14
---

# 知識庫綜述

> 這一頁是整個知識庫的「目前結論」。每次 ingest 若改變了整體看法，就更新這裡。

## 目前收錄範圍

目前有 24 個來源，涵蓋三個主題：

- **用 LLM 建立個人知識庫的方法**本身（[[src-llm-wiki-idea]]）。
- **AI 輔助開發的方法論**：[[tdd|TDD]] 與 [[sdd|SDD]]（[[src-tdd-vs-sdd]]），以及程式開發的 [[lint|lint（靜態分析）]]（[[src-what-is-lint]]）和 git 協作的 [[pull-request|Pull Request]]（[[src-what-is-pull-request]]）與讓多個 agent 平行工作的 [[git-worktree|git worktree]]（[[src-what-is-git-worktree]]；[[claude-code|Claude Code]] 的 `--worktree` 模式見 [[src-claude-code-worktrees]]），Claude Code 同時跑多個代理的五種方式（[[parallel-agents|平行代理]]，[[src-claude-code-parallel-agents]]）與把它們包成一個指令的 [[batch-command|`/batch`]]（[[src-claude-code-batch-command]]），[[lauren-tan|Lauren Tan]] 把 agent 的錯誤變成檢查的[[trust-pyramid|信任金字塔]]（演講逐字稿 [[src-all-code-is-slop-talk]]，二手、三手整理 [[src-agent-mistakes-into-checks]]、[[src-poteto-comments-to-lint]]；她其他作品的待研究清單見 [[src-poteto-fyi-sources]]），以及做成代理技能的工具 [[superpowers|Superpowers]]：它的說明、首發文章、兩個技能原文和一篇第三方評測（[[src-superpowers-readme]]、[[src-superpowers-announcement]]、[[src-superpowers-tdd-skill]]、[[src-superpowers-brainstorming-skill]]、[[src-superpowers-rave-review]]）。
- **LLM 的模型架構**：[[mixture-of-experts|混合專家模型（MoE）]]（[[src-what-is-moe]]），以及實例 [[mixtral|Mixtral]] 的官方論文和 NVIDIA 文件（[[src-mixtral-of-experts]]、[[src-nemo-mixtral]]），以及它的上位概念[[sparsity|稀疏性]]（[[src-what-is-sparsity]]）。這是新開的主題，和前兩者沒有直接關聯：前兩者談怎麼**使用** LLM，這裡談 LLM **內部**怎麼運作。

## 核心論點

1. **累積勝過重新檢索**：[[rag|RAG]] 每次查詢都重新拼湊知識；[[llm-wiki|LLM Wiki]] 把知識預先編譯成互相連結的頁面，並隨每個新來源與每次提問持續變豐富（[[src-llm-wiki-idea]]）。
2. **維護成本是知識庫成敗的關鍵**：人類的 wiki 通常因為維護負擔而荒廢；LLM 讓維護成本趨近於零（[[src-llm-wiki-idea]]）。
3. **這個想法並不新，新的是執行者**：[[memex|Memex]]（1945）早就描繪了私人、有關聯路徑的知識庫，缺的是維護者（[[src-llm-wiki-idea]]）。
4. **和 AI 協作時，先寫規則再動手**：[[sdd|SDD]] 主張先寫可驗證的規格，避免 AI 自行腦補；[[tdd|TDD]] 再用測試當護欄（[[src-tdd-vs-sdd]]）。LLM Wiki 的 `CLAUDE.md` 對應 SDD 的規格，兩個主題在這裡交會（推論）；lint 則不完全等於 TDD：lint 檢查**形式**，測試檢查**行為**，兩者互補（推論，見 [[lint]]）。[[lint]] 本身也遵循同一種分工：機械檢查形式，再由人（或 LLM）審查需要判斷的部分（[[src-what-is-lint]]）。
5. **方法論可以寫成代理必須遵守的技能**：[[superpowers|Superpowers]] 把釐清需求、寫計畫、TDD、審查做成自動觸發的[[agent-skills|技能]]，代理在任何任務前都要先檢查並遵守（[[src-superpowers-readme]]）。這讓「先寫規則再動手」從人的習慣變成工具強制的流程（推論）。技能的寫法刻意運用說服原則，並用壓力情境測試（[[src-superpowers-announcement]]）。
6. **「讀來源、萃取、寫成文件」是共通的核心動作**：Superpowers 作者把書交給代理萃取技能（[[src-superpowers-announcement]]），LLM Wiki 把來源 ingest 成知識頁（[[src-llm-wiki-idea]]）。差別只在產出是給代理執行，還是給人閱讀（推論）。
7. **約束 AI 代理，優先靠檢查而不是文字**：[[trust-pyramid|信任金字塔]]主張 agent 重複犯錯時，先改程式碼設計、再寫確定性檢查（[[lint]]、型別、測試）、再做驗證，最後才寫成文字規則（[[src-all-code-is-slop-talk]]）。她的理由是文字（包括註解）無法強制執行，而且 agent 會把它當成替自己辯護的地方（[[src-all-code-is-slop-talk]]）。這補充了論點 4 和 5：規則寫下來之後，還要盡量從文字層往上搬到機械檢查（推論）。本知識庫把 `CLAUDE.md` 的部分規則寫進 `lint.py` 和 pre-commit hook，就是這個方向（推論）。她的技能外掛 [[pstack]] 把這套想法做成工具：`/correct` 為每條規則配上強制它的檢查，`/no-prose` 刪掉已被檢查取代的文字；它的技能也不像 Superpowers 那樣自動觸發，而是手動呼叫（[[src-pstack-skills-selected]]）。

8. **大模型可以「大而不慢」，靠的是稀疏激活**：[[mixture-of-experts|MoE]] 由門控網路替每個 token 只挑少數專家計算，運算量跟著激活參數量走，總參數量可以大幅擴張；代價是所有專家仍要常駐記憶體（[[src-what-is-moe]]）。具體例子：Mixtral 8x7B 總參數 47B，每個 token 只用 13B，表現追平 Llama 2 70B（[[src-mixtral-of-experts]]）。MoE 是[[sparsity|激活稀疏]]的一種；另一種權重稀疏（剪枝）是把權重真的移除，才會連記憶體一起省（[[src-what-is-sparsity]]）。

## 開放問題

- LLM 撰寫的內容如何保證忠於來源？（見 [[src-llm-wiki-idea]] 的「疑問與後續」）
- 規模成長後，何時需要從 index 升級到搜尋工具（如 [[qmd]]）？
- SDD 的規格要寫到多細才算「可驗證」？SDD 本身仍只有 AI 彙整的二手資料（[[src-tdd-vs-sdd]]），缺 SDD 工具的一手說明；TDD 已有 Superpowers 技能原文（[[src-superpowers-tdd-skill]]）。另一方面，[[pstack]] 的作者主張「最好的規格就是程式碼」，刻意不做規劃（[[src-pstack-readme-guide]]）。
- Superpowers 有沒有效？第三方評價正反都有，但都是個人心得，沒有任何系統性評測（[[src-superpowers-rave-review]]）。README「自主工作幾小時」的說法也沒有人證實。
- 強調文字規則的 [[superpowers|Superpowers]] 和主張文字規則是最後手段的信任金字塔，該怎麼搭配？`CLAUDE.md` 裡還有哪些規則可以搬進 `lint.py`？（[[src-agent-mistakes-into-checks]]）pstack 提供了兩個具體做法：`/correct` 為每條規則配上強制它的東西，列成規則表；`/no-prose` 把規則分成重述、可強制、需要判斷三類（[[src-pstack-skills-selected]]）。
- MoE 的專家到底怎麼分工？二手資料說專家會專精於領域（[[src-what-is-moe]]），但 Mixtral 論文的路由分析找不到依主題分工的證據，只看到語法層面的規律（[[src-mixtral-of-experts]]）。路由器怎麼訓練、負載平衡怎麼處理，也還沒有來源說明。
