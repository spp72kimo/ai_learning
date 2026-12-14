# ai_learning：我的第二大腦

由 LLM 撰寫和維護的個人知識庫，採用「LLM Wiki」模式。

- **規則**：見 [`CLAUDE.md`](CLAUDE.md)
- **從哪裡開始讀**：[`wiki/index.md`](wiki/index.md)、[`wiki/overview.md`](wiki/overview.md)
- **最近做了什麼**：[`wiki/log.md`](wiki/log.md)（入口頁，紀錄依月份存在 `wiki/logs/`）

## 怎麼用

1. 用 Obsidian Web Clipper 存文章（會進 `Clippings/`），或直接貼給 LLM，然後說「ingest」。
2. 對 wiki 提問，好的答案可存進 `wiki/analyses/`。
3. 定期說「lint」做健康檢查。格式類的規則也可以自己跑 `python scripts/lint.py` 檢查。
4. 每次 commit 前會自動跑 lint，有 ERROR 就擋下。新 clone 先執行一次 `git config core.hooksPath scripts/hooks` 啟用。

建議用 [Obsidian](https://obsidian.md) 把整個資料夾當作 vault 開啟瀏覽。
