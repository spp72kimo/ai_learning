---
title: Claude Code 官方文件：平行執行代理（Run agents in parallel）
type: source
source_type: article
author: Anthropic（Claude Code 官方文件）
raw: raw/2026-12-14-claude-code-parallel-agents.md
tags: [claude-code, AI 代理, 平行代理, 子代理, 官方文件]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# Claude Code 官方文件：平行執行代理（Run agents in parallel）

> **可信度註記**：一手來源，是 [[claude-code|Claude Code]] 官方文件的總覽頁（`https://code.claude.com/docs/en/agents`），2026-12-14 下載。這是比較頁，每種方法只有一兩句說明，細節在各自的子頁。其中 agent view 標為研究預覽、agent teams 標為實驗性且預設關閉、projects 標為公開測試，功能狀態可能很快改變。

## 一句話總結

Claude Code 有五種同時處理多件事的方式：子代理、agent view、代理團隊、dynamic workflows、projects。它們的差別在於誰負責協調、工作者之間要不要溝通、在本機還是雲端跑。[[git-worktree|worktree]]、跨工作階段訊息和 `/batch` 只是輔助工具，本身不算一種方式。選法可以歸成三個問題：誰協調、要不要互相溝通、會不會改到同一批檔案。

## 重點

1. **五種方式**：

| 方式 | 是什麼 | 什麼時候用 |
| --- | --- | --- |
| 子代理（Subagents） | 同一個工作階段裡被委派的工作者，在自己的 context 做支線任務，只回傳摘要 | 支線任務會把搜尋結果、log、檔案內容灌進主對話，而這些之後用不到 |
| Agent view | `claude agents` 打開的單一畫面，派出並監看背景工作階段。研究預覽 | 有幾件獨立任務要交出去，一眼看狀態，需要時才介入 |
| 代理團隊（Agent teams） | 由一個 lead 管理多個協調的工作階段，有共用任務清單和代理間訊息。實驗性、預設關閉 | 要 Claude 自己拆專案、分派、讓工作者保持同步 |
| Projects | claude.ai/code 或桌面 App 裡的一個長期對話，Claude 開出稱為 threads 的平行工作階段，在雲端或透過 Remote Control 在本機跑。公開測試 | 工作跨很多任務、持續數天到數週，電腦關機也要繼續跑 |
| Dynamic workflows | 一支腳本跑很多子代理並交叉檢查結果 | 工作大到幾個子代理不夠，或需要結果互相驗證：全 codebase 稽核、500 個檔案的遷移、交叉查證的研究 |

2. **工作者一律是 Claude 工作階段**。要讓別的工具參與，得把它包成 MCP 伺服器給 Claude 用。
3. **三個輔助工具（不算一種方式）**：
   - **Worktrees**：讓每個工作階段有自己的 git checkout。用在你自己開的工作階段；agent view 派出的工作階段在改檔案前會自己搬進 worktree，子代理也可以各自一個。
   - **跨工作階段訊息（Cross-session messaging）**：讓 Claude 列出並傳訊給你在本機、其他機器或雲端的其他 Claude Code 工作階段，互相傳遞發現與狀態。
   - **`/batch`**：一個技能，讓 Claude 把一個大改動拆給 5 到 30 個各自在 worktree 裡的子代理。它是子代理＋worktree 的包裝，不是另一種協調方式。
4. **長得像、但解決不同問題的功能**：背景 bash 指令（只跑一個 shell 指令，不開代理）、分叉子代理（forked subagent，繼承完整對話 context，用 `/subtask` 開；`/fork` 則把整個工作階段複製成背景工作階段）、雲端排程任務（定時在雲端跑，不是在本機平行）。
5. **成本**：同時跑多個工作階段或子代理，token 用量會倍增。
6. **選擇的三個問題**：
   - **誰協調？** Claude 在一個對話裡委派 → 子代理；你交出去再回來看 → agent view；Claude 規劃、分派、監督 → 代理團隊；腳本拿著計畫、不靠 Claude 每一輪的判斷 → dynamic workflows。
   - **工作者要不要互相溝通？** 子代理只回報給開它的對話；agent view 的工作階段只回報給你；你自己開的工作階段（包括 agent view 派的）可用跨工作階段訊息；代理團隊的成員直接互傳訊息、共用任務清單。
   - **會不會改到同一批檔案？** 用 worktree 隔離。子代理和你自己開的工作階段可以各用一個；**代理團隊不會把成員隔離在 worktree 裡**，所以要事先切分，讓每個成員負責不同檔案。
7. **查看進度**：`claude agents`（agent view）、輸入 `@` 加子代理名稱首字（具名背景子代理）、`/tasks`（目前工作階段的所有背景項目，含已完成的子代理）、`/workflows`（dynamic workflows）。

## 值得注意的主張

- **子代理的主要用途是保護 context，不是加速**：文件給的使用時機是「支線任務會灌爆主對話」，而不是「想同時做更多事」（[[src-claude-code-parallel-agents]]）。代價是 token 用量倍增，所以不是任務多就該開（推論）。
- **Dynamic workflows 把「互相驗證」當成平行的理由之一**：多個代理從不同角度做同一件事再交叉比對，和[[trust-pyramid|信任金字塔]]中「驗證」那一層的精神相近（推論）。
- **代理團隊沒有檔案隔離**：這是五種方式中唯一明說要靠人事先切分檔案的。如果不切分，worktree 解決的「互相覆蓋」問題就會回來（推論，依 [[src-claude-code-worktrees]] 的隔離說明）。
- [[superpowers|Superpowers]] 的 `subagent-driven-development` 是「派子代理逐任務實作並審查」（[[src-superpowers-readme]]）。對照本文件，它屬於「Claude 在一個對話裡委派」的子代理類型，再配上 `using-git-worktrees` 做檔案隔離（推論）。

## 影響的頁面

- 新增：本頁、[[parallel-agents]]
- 更新：[[claude-code]]（簡介補上五種平行方式）、[[git-worktree]]（「與其他概念的關係」加上平行代理）、[[superpowers]]（相關頁面加連結）、[[src-claude-code-worktrees]]（疑問與後續標註已 ingest）、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- Dynamic workflows 和 `/batch` 都是「很多子代理」，差別在哪？文件說 workflows 有交叉檢查，`/batch` 是拆改動，可讀 *Orchestrate dynamic workflows* 頁確認。
- 對本知識庫來說，哪種方式值得用？例如一次 ingest 多個來源時，可以每個來源派一個子代理寫摘要，但 index、log、overview 是共用檔案，要由主對話統一寫（推論）。
- 代理團隊的檔案切分（*Avoid file conflicts*）具體怎麼做？可讀 *Orchestrate agent teams* 頁。
