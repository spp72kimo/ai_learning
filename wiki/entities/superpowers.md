---
title: Superpowers
type: entity
tags: [工具, AI 代理, AI 輔助開發, 技能]
sources: ["[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-superpowers-tdd-skill]]", "[[src-superpowers-brainstorming-skill]]", "[[src-superpowers-rave-review]]", "[[src-pstack-readme-guide]]", "[[src-pstack-skills-selected]]"]
created: 2026-12-12
updated: 2026-12-14
---

# Superpowers

## 簡介

給 AI 程式代理用的開源技能框架和軟體開發方法論，由 Jesse Vincent 與 Prime Radiant 團隊開發，MIT 授權。網址：https://github.com/obra/superpowers（[[src-superpowers-readme]]）。

它由一組可組合的[[agent-skills|技能]]和一段啟動指令組成。代理在任何任務前都會檢查有沒有相關技能，技能自動觸發、而且是強制流程（[[src-superpowers-readme]]）。基本流程是：釐清需求（brainstorming）→ 寫計畫（writing-plans）→ 開獨立分支（using-git-worktrees，見 [[git-worktree]]）→ 子代理逐任務執行 → 強制 [[tdd|TDD]] → 程式碼審查 → 收尾合併（[[src-superpowers-readme]]）。

2025-10-09 首次發布，契機是 Anthropic 當天推出 [[claude-code|Claude Code]] 外掛系統。作者認為整套東西最重要的是技能，而不是流程：代理可以自己寫技能，技能本身也用壓力情境測試；技能的寫法刻意運用說服心理學原則，讓代理更守規矩（[[src-superpowers-announcement]]）。

兩個核心技能的實際規則比 README 嚴格得多：test-driven-development 規定沒有先失敗的測試就不准寫程式碼，並預先反駁代理可能找的藉口（[[src-superpowers-tdd-skill]]）；brainstorming 規定設計被核准前什麼都不能做，但需求已經清楚的小事可以直接做（[[src-superpowers-brainstorming-skill]]）。

Claude Code 安裝方式：`/plugin install superpowers@claude-plugins-official`。另外支援 Codex、Cursor、Gemini CLI、GitHub Copilot CLI、OpenCode 等十多種代理工具（[[src-superpowers-readme]]）。

## 與本知識庫的關係

本知識庫中 [[tdd|TDD]] 與 [[sdd|SDD]] 在 AI 輔助開發上的實際應用案例：把「先規格、再計畫、測試先行」寫成代理必須遵守的技能。本知識庫的 `CLAUDE.md` 也是用文件規範 LLM 的行為，兩者做法相近。（推論）

## 評價

- **正面**：第三方使用者 Evan Schwartz 認為它比原版 Claude Code 更有生產力、做出來的功能更正確，主要因為規劃是漸進的：先選方向、再看草案、最後才寫完整文件（[[src-superpowers-rave-review]]）。
- **反面**：Hacker News 上有人認為用了反而錯更多、規格和計畫分兩步多餘、比較適合沒經驗的人（[[src-superpowers-rave-review]] 整理的討論串）。
- **沒有數據**：正反兩方都只有個人心得，目前找不到系統性評測。

## 說法差異

- **自主程度**：README 說代理常常能連續自主工作幾個小時不偏離計畫（[[src-superpowers-readme]]）；Schwartz 描述的實際使用是每個階段都要人核准，自主只發生在實作計畫核准之後（[[src-superpowers-rave-review]]）。兩者不一定衝突，但宣傳形象和使用體驗的重點不同。
- **是否接受新技能**：首發文章歡迎大家送新技能的 PR（[[src-superpowers-announcement]]）；現在的 README 說一般不接受新增技能（[[src-superpowers-readme]]）。這是立場隨時間改變，以較新的 README 為準。

## 和 pstack 的對照

[[lauren-tan|Lauren Tan]] 的 [[pstack]] 是另一個代理技能外掛，兩者有三點明顯不同：

- **觸發方式**：Superpowers 的技能自動觸發，而且是強制流程（[[src-superpowers-readme]]）；pstack 讀過的技能都設成只能手動呼叫（[[src-pstack-skills-selected]]）。
- **規劃**：Superpowers 的基本流程是先釐清需求、再寫計畫（[[src-superpowers-readme]]）；pstack 刻意沒有規劃技能，README 說「最好的規格就是程式碼」，有疑問就做原型（[[src-pstack-readme-guide]]）。
- **文字規則的地位**：Superpowers 用說服原則把技能寫得更強硬（[[src-superpowers-announcement]]）；pstack 的 `/no-prose` 把能強制執行的文字規則改寫成檢查，剩下的文字要通過盲測才保留（[[src-pstack-skills-selected]]）。

兩者也有共通點：都重視驗證、都用子代理和 worktree 平行工作、都把技能修改當成要測試的東西（[[src-superpowers-announcement]]、[[src-pstack-readme-guide]]）。

## 相關頁面

- [[agent-skills]]、[[tdd]]、[[sdd]]、[[git-worktree]]、[[claude-code]]、[[parallel-agents]]、[[pstack]]
- 綜合分析：[[2026-12-12-superpowers-evaluation]]
- 來源：[[src-superpowers-readme]]、[[src-superpowers-announcement]]、[[src-superpowers-tdd-skill]]、[[src-superpowers-brainstorming-skill]]、[[src-superpowers-rave-review]]

## 來源

- [[src-superpowers-readme]]
- [[src-superpowers-announcement]]
- [[src-superpowers-tdd-skill]]
- [[src-superpowers-brainstorming-skill]]
- [[src-superpowers-rave-review]]
