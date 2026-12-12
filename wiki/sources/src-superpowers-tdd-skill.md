---
title: Superpowers 的 test-driven-development 技能
type: source
source_type: other
author: Jesse Vincent 與 Prime Radiant
raw: raw/2026-12-12-superpowers-tdd-skill.md
tags: [TDD, 測試, 技能, AI 代理]
sources: []
created: 2026-12-12
updated: 2026-12-12
---

# Superpowers 的 test-driven-development 技能

> **來源說明**：[[superpowers|Superpowers]] 的 `skills/test-driven-development/SKILL.md`，2026-12-12 從 GitHub main 分支下載原文。這是代理實際讀取並執行的規則，不是介紹文章；它會隨版本更新。

## 一句話總結

把 [[tdd|TDD]] 寫成代理不能討價還價的規則：沒有先失敗的測試，就不准寫正式程式碼；違反了就刪掉重來，並預先列出代理可能找的藉口逐條反駁。

## 重點

1. **觸發時機**：實作任何功能或修 bug、在寫實作程式碼之前（frontmatter 的 description）。新功能、修 bug、重構、行為改變都適用（[[src-superpowers-tdd-skill]]）。
2. **核心原則**：「If you didn't watch the test fail, you don't know if it tests the right thing.」沒看過測試失敗，就不知道它測的是不是對的東西（[[src-superpowers-tdd-skill]]）。
3. **鐵律**：「NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST」。先寫了程式碼就刪掉，不能留著參考、不能邊寫測試邊改它、不能看，「Delete means delete」（[[src-superpowers-tdd-skill]]）。
4. **紅燈和綠燈都要驗證**：紅燈要確認測試是「失敗」而不是「出錯」，而且是因為功能還沒做才失敗，不是打錯字；測試一寫就通過，代表測的是既有行為，要修測試。綠燈要確認全部測試通過、輸出沒有錯誤或警告；測試失敗時改程式碼，不改測試（[[src-superpowers-tdd-skill]]）。
5. **跑整個測試套件**：只跑自己寫的測試不算綠燈。完成前要跑專案的測試指令；看到失敗的測試（即使不是自己造成的）卻沒回報，等於「以省略造假」（[[src-superpowers-tdd-skill]]）。
6. **好測試的標準**：一次只測一個行為（名稱裡有「and」就拆開）、名稱描述行為、用真的程式碼，除非無法避免否則不用 mock（[[src-superpowers-tdd-skill]]）。
7. **綠燈階段守 YAGNI**：只寫剛好能通過測試的程式碼，不加功能、不順手重構別的地方（[[src-superpowers-tdd-skill]]）。
8. **例外只有三種**，而且要先問人：用完即丟的原型、自動產生的程式碼、設定檔（[[src-superpowers-tdd-skill]]）。

## 藉口與反駁（整理自原文）

| 藉口 | 技能的反駁 |
|---|---|
| 太簡單不用測 | 簡單的程式碼也會壞，測試只要 30 秒 |
| 我之後再補測試 | 事後寫的測試一寫就通過，什麼都證明不了 |
| 事後測試也能達到同樣目的 | 事前測試回答「應該做什麼」，事後測試回答「現在做了什麼」，會被已寫的程式碼帶偏 |
| 我已經手動測過 | 手動測試沒有紀錄、不能重跑 |
| 刪掉幾小時的成果太浪費 | 沉沒成本謬誤；留著不能信任的程式碼才是浪費 |
| 我要先探索 | 可以，但探索完丟掉，再從 TDD 開始 |
| 測試很難寫 | 難測代表難用，設計太複雜 |
| TDD 會拖慢我 | 不做 TDD 等於在正式環境除錯，更慢 |

出現這些念頭就是「紅旗」，一律「Delete code. Start over with TDD.」（[[src-superpowers-tdd-skill]]）

## 值得注意的主張

- 「Violating the letter of the rules is violating the spirit of the rules.」：直接封住「我遵守的是精神，不是形式」這條退路。
- 卡住時的對照表把測試困難當成設計訊號：必須 mock 一切代表耦合太深，該用依賴注入（dependency injection）。
- 「Never fix bugs without a test.」：修 bug 要先寫能重現它的失敗測試。

## 與本知識庫的關聯（推論）

這份技能就是 [[src-superpowers-announcement]] 說的「說服原則」的實例：全大寫的鐵律、「No exceptions」、預先反駁藉口，都是在對 LLM 施加權威和承諾。和 [[src-tdd-vs-sdd]] 的 TDD 說明相比，內容沒有矛盾，但多了「怎麼防止執行者偷懶」這一層，因為執行者是會自我合理化的 AI。（推論）

## 影響的頁面

- 新增：本頁
- 更新：[[tdd]]、[[superpowers]]、[[agent-skills]]、[[index]]、[[log]]

## 疑問與後續

- 技能引用的 `writing-good-tests.md` 沒有存檔，裡面有「寫測試前先說出哪個正式程式碼的改動會讓它失敗」等規則。
- 這麼嚴格的規則在探索性、不確定需求的工作上會不會反而礙事？第三方評價見 [[src-superpowers-rave-review]]。
