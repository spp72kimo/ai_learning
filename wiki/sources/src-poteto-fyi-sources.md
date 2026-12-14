---
title: poteto.fyi 來源總表：Lauren Tan 的文章、演講與貼文清單
type: source
source_type: other
author: 未知（poteto.fyi，社群非官方整理專案）
raw: raw/2026-12-14-poteto-fyi-sources.md
tags: [AI 代理, AI 輔助開發, 閱讀清單, 人物]
sources: []
created: 2026-12-14
updated: 2026-12-14
---

# poteto.fyi 來源總表：Lauren Tan 的文章、演講與貼文清單

> **可信度註記**：poteto.fyi 是**社群非官方**整理網站。頁面寫明它和 SpaceXSI、Cursor、[[lauren-tan|Lauren Tan]] 都沒有官方隸屬關係，也沒有寫經營者是誰。網站說所有內容都「嚴格核對自第一手原文」，資料擷取日是 2026-12-06，這是它自己的說法，沒有經過驗證。本頁只把它當作**索引**，用來找到原始連結；內容主張要等讀過原文才能寫進 wiki。X 上的內容可能要登入才能讀，抓不到時可以改用 Web Clipper 剪存到 `Clippings/`。

## 一句話總結

這是 Lauren Tan（@poteto）公開作品的清單，共 57 項：8 篇 X 長文、10 場訪談與演講、39 則 X 貼文，另外列了 pstack 的開源 repo 和她推薦的一本書。本頁把它整理成待研究清單，已 ingest 的項目會打勾。

## 重點

1. **X 長文（8 篇）**：主題集中在 pstack、agent 迴圈和「寫程式已死」系列，是她最完整的書面論述。
2. **訪談與演講（10 場）**：只有 [[src-all-code-is-slop-talk|All Code Is Slop]] 已經 ingest。其他場多半在談 Grok Bot，可能有助於釐清她在 Cursor 和 SpaceXSI 的時間線。
3. **X 貼文（39 則）**：網站依按讚數排序，多半是可以直接使用的提示詞或短原則。按讚數是網站在 2026-12-06 擷取的快照。
4. **pstack**：她的開源技能組，放在 `github.com/cursor/plugins/tree/main/pstack`。網站核對的版本是 v0.15.51，含 10 篇官方 Guide 和 60 個技能目錄。repo 放在 cursor 組織底下，這也是時間線的一條線索（推論）。
5. **書**：《葛洛夫給經理人的第一課》（*High Output Management*，Andrew S. Grove）。網站說她把這本書推薦為管理 agent 的讀物，出處是 X 貼文和〈Loops You Can Trust〉。

## 待研究清單

「關聯」欄寫的是這個項目和本知識庫哪些頁面有關，都是依標題判斷的推論，還沒讀過原文。

### 一、X 長文

- [ ] 2026-01-22〈deepcoding：把上下文前置〉 [X](https://x.com/poteto/status/2014257661035094246)
- [ ] 2026-01-23〈Coding is Dead, Long Live Engineering〉 [X](https://x.com/poteto/status/2014823103239749881)
- [ ] 2026-05-25〈How I Use Cursor（先深後廣）〉 [X](https://x.com/poteto/status/2058975157503570132)
- [ ] 2026-06-24〈Loops You Can Trust：把 agent 佇列當早餐工廠來管〉 [X](https://x.com/poteto/status/2069824386283319343)。關聯：[[parallel-agents]]
- [ ] 2026-08-31〈The Complete Guide to pstack Pt. 1：驗證就是一切〉 [X](https://x.com/poteto/status/2094457600259842065)。關聯：[[trust-pyramid]] 的驗證層
- [ ] 2026-09-09〈The Complete Guide to pstack Pt. 2：研究、計畫與架構〉 [X](https://x.com/poteto/status/2097732320606507506)。關聯：[[superpowers]]
- [ ] 2026-09-25〈Coding is dead, long live Coding〉 [X](https://x.com/poteto/status/2103571281014861957)
- [ ] 2026-11-18〈Automate Anything with Grok Bot〉 [X](https://x.com/poteto/status/2123159537016533493)

### 二、訪談與演講

- [ ] 2026-08-13 MTS〈Are Agents About to Replace Software Engineering?〉（28:41） [YouTube](https://www.youtube.com/watch?v=A63sedG-p5Q)
- [ ] 2026-08-25〈Lauren Tan XAi Grokbot〉完整演講（59:41） [YouTube](https://www.youtube.com/watch?v=Cmoh-yR-usA)
- [ ] 2026-09-21 X 演講〈here's how i shipped 2,500 PRs last month to production〉（38:02） [X](https://x.com/poteto/status/2102050467505430555)。關聯：[[trust-pyramid]]、[[pull-request]]
- [ ] 2026-09-26 Perfology〈How a SpaceX AI Engineer Builds a Team of AI Agents〉（55:04） [YouTube](https://www.youtube.com/watch?v=7jeWwLvx0F0)
- [ ] 2026-09-27 Peter Yang〈We Built Grok Bot. Here Are Our 14 Best Bots〉（45:04） [YouTube](https://www.youtube.com/watch?v=xZ5TEaleUdg)
- [ ] 2026-10-03 Matt Pocock〈LIVE: Poteto (creator of pstack) on shipping 1,000's of PR's a month at SpaceX〉（1:05:36） [YouTube](https://www.youtube.com/watch?v=MN9dGgmLyso)
- [x] 2026-11-14 AI Engineer〈All Code Is Slop (Except Mine)〉（17:31） [YouTube](https://www.youtube.com/watch?v=O_zcc6Xl12g)。已 ingest 為 [[src-all-code-is-slop-talk]]
- [ ] 2026-11-14 YC The Lightcone〈The Rise Of AI Coworkers〉（1:00:06） [YouTube](https://www.youtube.com/watch?v=y1-9yeYLJUo)
- [ ] 2026-11-20 Matt Palmer〈Grok Bot Q&A with Lauren Tan〉（1:26:32） [YouTube](https://www.youtube.com/watch?v=doLKqG8TefU)
- [ ] 2026-12-04 Latent Space〈Why AI Agents Are Turning Into Bots〉（1:02:38） [YouTube](https://www.youtube.com/watch?v=wyM8cSv85hk)

### 三、X 貼文

依日期排序，網站原本是依按讚數排序。

- [ ] 2026-06-12 從零開始，讓規則從失敗裡長出來 [X](https://x.com/poteto/status/2065261102888575028)。關聯：[[trust-pyramid]]
- [ ] 2026-07-30 驗證 skill 與 feature map [X](https://x.com/poteto/status/2082874054483255805)。關聯：[[trust-pyramid]] 的驗證層
- [ ] 2026-08-13 雲端 agent + 驗證 swarm [X](https://x.com/poteto/status/2087977008253071816)。關聯：[[parallel-agents]]
- [ ] 2026-08-20 每個團隊都需要一個園丁 [X](https://x.com/poteto/status/2090546476464451907)
- [ ] 2026-09-08 兩條核心原則：質疑前提、測行為不測實作 [X](https://x.com/poteto/status/2097380152703615396)。關聯：[[tdd]]
- [ ] 2026-09-29 讓 agent 複述你的目標 [X](https://x.com/poteto/status/2104744961904394699)
- [ ] 2026-10-04 /correct：別微管理，去改環境 [X](https://x.com/poteto/status/2106542593656111276)。關聯：[[trust-pyramid]]
- [ ] 2026-10-06 用兩個 Team Bot 自動化發布與 QA [X](https://x.com/poteto/status/2107527180263829827)
- [ ] 2026-10-08 產量為什麼重要 [X](https://x.com/poteto/status/2108290818746528017)
- [ ] 2026-10-10 同時跑 16 個 Project 之後的追進度提示詞 [X](https://x.com/poteto/status/2109024196760305861)
- [ ] 2026-10-12 驗證迴圈是 agentic loop 的入口 [X](https://x.com/poteto/status/2109436202554372476)
- [ ] 2026-10-12 你的程式碼庫就是記憶 [X](https://x.com/poteto/status/2109699980248408574)。關聯：[[llm-wiki]]
- [ ] 2026-10-13 寫作即思考，別讓 agent 代筆 [X](https://x.com/poteto/status/2109885001584292091)
- [ ] 2026-10-13 禁掉註解，用 /no-comments 除草 [X](https://x.com/poteto/status/2110149626133438732)。關聯：[[lint]]、[[src-poteto-comments-to-lint]]
- [ ] 2026-10-14 讓 agent 說出它用了哪條原則 [X](https://x.com/poteto/status/2110496830429839869)
- [ ] 2026-10-15 pstack 十秒上手 [X](https://x.com/poteto/status/2110757066709356851)
- [x] 2026-10-16 信任 agent 的反金字塔 [X](https://x.com/poteto/status/2111133080526495985)。已 ingest 為 [[src-trust-inverse-pyramid-post]]，附圖已存進 `raw/assets/`
- [ ] 2026-10-26 yminsky 的程式碼庫改造建議 [X](https://x.com/poteto/status/2114626630429913383)
- [ ] 2026-10-27 tibot：唯讀的提及監控 bot [X](https://x.com/poteto/status/2115205951649423585)
- [ ] 2026-10-29 /statechart 穩定版 [X](https://x.com/poteto/status/2115880102601101414)
- [ ] 2026-10-31 Grok Bot：高品質 bot 與團隊管理指南 [X](https://x.com/poteto/status/2116576229319233596)
- [ ] 2026-11-01 tibo.dog：把約束寫進檔案路徑和 lint [X](https://x.com/poteto/status/2117043478140276847)。關聯：[[lint]]
- [ ] 2026-11-03 對抗式 Review 往往浪費 Token，不如做實證＋形式化驗證 [X](https://x.com/poteto/status/2117437607940681849)
- [ ] 2026-11-05 形式方法的能力邊界與分層 [X](https://x.com/poteto/status/2118416074601545968)
- [ ] 2026-11-06 你不需要「軟體工廠」，你需要的是紮實的軟體工程與確定性投資 [X](https://x.com/poteto/status/2118613050462728659)。關聯：[[trust-pyramid]]
- [ ] 2026-11-08 把實作「蒸餾成一段 prompt」 [X](https://x.com/poteto/status/2119313623155888626)
- [ ] 2026-11-08 狀態機建模＋流程圖提示詞 [X](https://x.com/poteto/status/2119521036660314339)
- [ ] 2026-11-14 別問「該不該做」，先用 Agent 做出 Demo 再討論 [X](https://x.com/poteto/status/2121417335055831368)
- [ ] 2026-11-14 「小修補」有害 [X](https://x.com/poteto/status/2121646643124809848)
- [ ] 2026-11-24 /reframe：知道要什麼但說不清 [X](https://x.com/poteto/status/2125029185379008573)
- [ ] 2026-11-28 讓提示詞「稍微妄想一點」 [X](https://x.com/poteto/status/2126754224843473374)。網站統計按讚數最高
- [ ] 2026-11-29 在提示詞裡撒「empirical」 [X](https://x.com/poteto/status/2127183911050690606)
- [ ] 2026-11-30 管理 Agent 很值得讀的一本書：《葛洛夫給經理人的第一課》 [X](https://x.com/poteto/status/2127525487660683349)
- [ ] 2026-12-01 把 routine 改成事件驅動 [X](https://x.com/poteto/status/2127826975704088770)
- [ ] 2026-12-02 詞彙即能力：你只能要求你能想像的東西 [X](https://x.com/poteto/status/2128224903812006072)
- [ ] 2026-12-03 非結構化文字是負債 [X](https://x.com/poteto/status/2128593148456898836)
- [ ] 2026-12-03 稽核所有非結構化的 agent 文字（四步提示詞） [X](https://x.com/poteto/status/2128595523787431957)。關聯：[[agent-skills]]、`CLAUDE.md`
- [ ] 2026-12-05 samwise：幫程式碼庫除草的園丁 bot [X](https://x.com/poteto/status/2129302748898484386)
- [ ] 2026-12-06 中央集權的軟體工廠是計畫經濟，該押注在個體卓越上 [X](https://x.com/poteto/status/2129382835240710394)

### 四、其他

- [x] pstack 開源 repo（含 10 篇官方 Guide） [GitHub](https://github.com/cursor/plugins/tree/main/pstack)。已 ingest README、Guide 與 11 個技能，見 [[src-pstack-readme-guide]]、[[src-pstack-skills-selected]]；版本 0.15.51、60 個技能與 10 篇 Guide 和網站說法一致
- [ ] 《葛洛夫給經理人的第一課》（*High Output Management*，Andrew S. Grove）

## 值得注意的主張

- 網站自稱「零二手轉述、零憑空補全」，但它本身就是二手整理，而且經營者不明。
- 網站另有幾個分頁，本次沒有讀取：依症狀找解法（`/zh-tw/fix`）、12 個術語的詞彙表（`/zh-tw/glossary`）、每個數字附出處與秒數的硬數據清單（`/zh-tw/facts`）。查證數字時可以拿 `/facts` 當線索。
- 演講影片的日期，網站寫 2026-11-14，那是 YouTube 上架日；演講本身是 2026-11-11（[[src-all-code-is-slop-talk]]）。
- X 演講的標題寫「2,500 個 PR」（2026-09），AI Engineer 演講是 3,000 個（2026-11）。兩個數字講的是不同月份，不算矛盾（推論）。

## 影響的頁面

- 新增：本頁
- 更新：[[lauren-tan]]（作品清單改引本頁）、[[trust-pyramid]]（〈信任 agent 的反金字塔〉貼文改引本頁）、[[overview]]、[[index]]、[[log]]

## 疑問與後續

- 建議的研究順序（推論）：
  1. 〈信任 agent 的反金字塔〉貼文，確認[[trust-pyramid|信任金字塔]]最早的版本。
  2. pstack repo 的 Guide，GitHub 一手文件，容易抓，可以和 [[superpowers]] 比較。
  3. 〈/no-comments〉和〈tibo.dog〉兩則貼文，補強 [[lint]]。
  4. YC Lightcone 或 Latent Space 的訪談，釐清時間線。
- 讀完的項目在本頁打勾，並連到新的來源摘要頁。
