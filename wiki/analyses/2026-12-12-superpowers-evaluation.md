---
title: Superpowers 評估：設計理念、實際規則與外界評價
type: analysis
tags: [AI 代理, AI 輔助開發, 技能, TDD, SDD, 評估]
sources: ["[[src-superpowers-readme]]", "[[src-superpowers-announcement]]", "[[src-superpowers-tdd-skill]]", "[[src-superpowers-brainstorming-skill]]", "[[src-superpowers-rave-review]]", "[[src-tdd-vs-sdd]]", "[[src-llm-wiki-idea]]"]
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers 評估：設計理念、實際規則與外界評價

## 問題

[[superpowers|Superpowers]] 是什麼樣的設計？它的 README 宣傳和實際規則、外界評價對得上嗎？它和本知識庫的 [[tdd|TDD]]、[[sdd|SDD]]、[[llm-wiki|LLM Wiki]] 有什麼關係？

## 結論

1. **核心賣點是「技能」而不是流程**。流程（釐清需求 → 計畫 → TDD → 審查）是把作者既有的習慣包裝起來；作者自己認為真正重要的是技能：代理能自己寫技能，技能本身也用壓力情境測試（[[src-superpowers-announcement]]）。
2. **實際規則比 README 給人的印象更嚴格，也更有彈性**。TDD 技能嚴格到會刪掉先寫的程式碼，還預先反駁各種藉口（[[src-superpowers-tdd-skill]]）；brainstorming 技能則讓需求清楚的小事直接做，只有缺資訊才對話（[[src-superpowers-brainstorming-skill]]）。嚴格的部分在「怎麼驗證」，彈性的部分在「要不要停下來問」。（推論）
3. **規則的寫法本身就是設計的一部分**。作者刻意用說服心理學原則（權威、承諾等）讓代理守規矩（[[src-superpowers-announcement]]），TDD 技能的全大寫鐵律和「藉口與反駁」表就是例子（[[src-superpowers-tdd-skill]]）。
4. **效果沒有被證實**。正面評價（「更有生產力、更正確」）和反面評價（「錯得更多」「還是同一個 Claude」）都只是個人心得，目前找不到任何系統性評測（[[src-superpowers-rave-review]]）。README「自主工作幾小時」的說法也沒有第三方證實（[[src-superpowers-readme]]、[[src-superpowers-rave-review]]）。
5. **它是 SDD 加 TDD 落實在 AI 代理上的實例**：brainstorming 是規格階段，TDD 技能是護欄，正好對應 [[src-tdd-vs-sdd]]「SDD 是藍圖、TDD 是護欄」的說法。（推論）
6. **和 LLM Wiki 有同一個核心動作**：把來源交給 LLM，讓它萃取新知、寫成文件累積下來；差別只在產出給代理執行（技能），還是給人閱讀（wiki 頁面）。（推論）

## 推論過程

### 一、宣傳和實際使用的差距

README 描述的是高度自主的畫面：你說「go」之後，代理常常能連續工作幾個小時不偏離計畫（[[src-superpowers-readme]]）。Schwartz 描述的實際使用則是一連串的人工核准：選做法、看計畫草案、核准設計文件、核准實作計畫，之後才進入自主執行（[[src-superpowers-rave-review]]）。brainstorming 技能的 HARD-GATE 也規定設計核准前什麼都不能做（[[src-superpowers-brainstorming-skill]]）。

兩者不衝突：自主只發生在「規格和計畫都談定之後」。但這表示 Superpowers 的價值比較像「讓人在前期把關，換取後期的自主」，而不是「讓人整段放手」。（推論）

### 二、為什麼評價兩極

外界的批評集中在兩點：流程太重（規格和計畫分兩步多餘、適合沒經驗的人），以及結果不一定更好（[[src-superpowers-rave-review]] 整理的 Hacker News 討論串）。

可能的解釋（推論）：
- **流程的價值取決於使用者原本的習慣**。原本就會先想清楚、小步前進的資深開發者，收穫有限，甚至嫌麻煩；原本習慣直接叫 AI 動手的人，收穫最大。
- **版本差異**：brainstorming 技能現在規定小事直接做（[[src-superpowers-brainstorming-skill]]），而早期版本「它問了我多少問題才肯寫程式」是作者自己強調的特色（[[src-superpowers-announcement]]）。不同時期的使用者可能用到很不一樣的版本。來源沒有說明這條規則是什麼時候加的。
- **沒有評測**：在沒有對照實驗之前，正反兩方都無法證明自己的說法。

### 三、說服原則：優點和疑慮

作者的立場是：用說服手法不是為了越獄，而是讓模型更可靠、更有紀律；他也提到有研究證實 Cialdini 的原則對 LLM 有效（[[src-superpowers-announcement]]）。

疑慮（推論）：規則越強硬，代理越不會在該變通時變通。TDD 技能只留了三種例外，而且都要先問人（[[src-superpowers-tdd-skill]]）。這可能就是「小任務被過度處理」這類抱怨的來源之一，但目前沒有來源直接證實這個因果。

### 四、和本知識庫的對照

| 面向 | Superpowers | 本知識庫（LLM Wiki） |
|---|---|---|
| 規則文件 | 多個依情境觸發的技能（[[src-superpowers-readme]]） | 一份常駐的 `CLAUDE.md`（[[src-llm-wiki-idea]]） |
| 先規格再動手 | brainstorming 的設計核准閘門（[[src-superpowers-brainstorming-skill]]） | ingest 的「討論」步驟（推論） |
| 事後檢查 | TDD、verification-before-completion（[[src-superpowers-readme]]） | `scripts/lint.py`（推論） |
| 萃取與累積 | 把書交給代理萃取技能（[[src-superpowers-announcement]]） | 把來源 ingest 成 wiki 頁面（[[src-llm-wiki-idea]]） |
| 規則本身的測試 | 用子代理做壓力測試（[[src-superpowers-announcement]]） | 尚無（推論） |

最後一列是本知識庫可以借鏡的地方：`CLAUDE.md` 的規則目前只靠 lint 事後檢查產出，沒有測試「LLM 在壓力情境下會不會照規則做」。例如使用者說「快一點，不用管格式」時，LLM 會不會略過 index 或 log 的更新？（推論）

## 來源

- [[src-superpowers-readme]]
- [[src-superpowers-announcement]]
- [[src-superpowers-tdd-skill]]
- [[src-superpowers-brainstorming-skill]]
- [[src-superpowers-rave-review]]
- [[src-tdd-vs-sdd]]
- [[src-llm-wiki-idea]]
