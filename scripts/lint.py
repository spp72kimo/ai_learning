#!/usr/bin/env python3
"""LLM Wiki 的機械式健康檢查。

把 CLAUDE.md 裡「可以機械判斷」的規則寫成自動檢查（類似 TDD 的測試）。
需要判斷力的項目（矛盾、過時主張、摘要是否忠於原文）仍由 LLM 在 lint 時處理。

用法：在 repo 根目錄執行 `python scripts/lint.py`
結束碼：有 ERROR 時為 1，否則為 0（WARN 不影響結束碼）。
只用 Python 標準函式庫。
"""

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"

# 不算一般內容頁的導航檔：index、log（月份入口頁），以及 logs/ 底下的月份紀錄檔
NAV_FILES = {"index", "log"}
LOG_DIR = WIKI / "logs"
LOG_FILE_NAME = re.compile(r"^log-(\d{4}-\d{2})$")


def is_nav(name, path):
    return name in NAV_FILES or path.parent == LOG_DIR

TYPE_BY_DIR = {
    "sources": "source",
    "entities": "entity",
    "concepts": "concept",
    "analyses": "analysis",
}
VALID_TYPES = {"source", "entity", "concept", "analysis", "overview"}
VALID_SOURCE_TYPES = {"article", "paper", "book-chapter", "podcast", "video", "note", "other"}

REQUIRED_SECTIONS = {
    "source": ["一句話總結", "重點", "值得注意的主張", "影響的頁面", "疑問與後續"],
    "entity": ["簡介", "與本知識庫的關係", "相關頁面", "來源"],
    "concept": ["定義", "重點", "與其他概念的關係", "矛盾與未解問題", "來源"],
    "analysis": ["問題", "結論", "推論過程", "來源"],
}

# 引用檢查：這些類型的頁面，每個內容段落都要引用來源摘要頁，或標明「推論」
CITE_TYPES = {"concept", "entity", "analysis"}
# 不寫主張的段落：清單、導航、問題敘述、資料缺口、與本 wiki 的操作關係
CITE_EXEMPT = {"來源", "相關頁面", "與其他概念的關係", "問題", "矛盾與未解問題", "與本知識庫的關係"}

KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LINK = re.compile(r"\[\[([^\]]+?)\]\]")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+)(?!`).*?(?<!`)\1(?!`)")
# 新紀錄帶時間 [YYYY-MM-DD HH:MM]；舊紀錄只有日期，因 log 只能追加而保留，故時間為選用
LOG_HEADER = re.compile(r"^## \[\d{4}-\d{2}-\d{2}(?: (?:[01]\d|2[0-3]):[0-5]\d)?\] (init|ingest|query|lint|schema) \| .+$")
RAW_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.[A-Za-z0-9]+$")

errors = []
warnings = []


def err(path, msg):
    errors.append(f"{rel(path)}：{msg}")


def warn(path, msg):
    warnings.append(f"{rel(path)}：{msg}")


def rel(path):
    try:
        return Path(path).relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def parse_frontmatter(text):
    """回傳 (dict, body)。只處理本 wiki 用到的簡單 `key: value` 格式。"""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end == -1:
        return None, text
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip()
    return fm, text[end + 4:]


def strip_code(text):
    """去掉程式碼區塊與行內程式碼。Obsidian 不把程式碼裡的 [[...]] 當成連結，lint 也不該。"""
    out, fence = [], None
    for line in text.split("\n"):
        m = FENCE.match(line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            out.append("")
            continue
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(INLINE_CODE.sub("", line))
    return "\n".join(out)


def uncited_sections(body):
    """回傳 (標題, 內容) 清單：不在豁免名單、有內容，卻沒有 [[src-…]] 也沒有「推論」的段落。"""
    parts = re.split(r"^##\s+(.+?)\s*$", strip_code(body), flags=re.M)
    found = []
    for heading, content in zip(parts[1::2], parts[2::2]):
        content = content.strip()
        if heading in CITE_EXEMPT or not content or content.startswith("目前沒有"):
            continue
        if "[[src-" in content or "推論" in content:
            continue
        found.append((heading, content))
    return found


def link_target(raw):
    target = raw.split("|", 1)[0].split("#", 1)[0]
    return target.rstrip("\\").strip()


def git(*args):
    try:
        out = subprocess.run(
            ["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8"
        )
        return out.stdout if out.returncode == 0 else None
    except FileNotFoundError:
        return None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    pages = {}  # name -> Path
    for path in sorted(WIKI.rglob("*.md")):
        name = path.stem
        # 規則：檔名唯一
        if name in pages:
            err(path, f"檔名和 {rel(pages[name])} 重複（wiki 檔名必須唯一）")
        pages[name] = path

    texts = {name: read(p) for name, p in pages.items()}
    inbound = defaultdict(set)

    for name, path in pages.items():
        text = texts[name]
        folder = path.parent.name

        # 規則：檔名格式
        if not KEBAB.match(name):
            err(path, "檔名不是小寫英文 kebab-case")
        if folder == "sources" and not name.startswith("src-"):
            err(path, "來源摘要檔名要以 src- 開頭")
        if folder == "analyses" and not re.match(r"^\d{4}-\d{2}-\d{2}-", name):
            err(path, "分析頁檔名要以 YYYY-MM-DD- 開頭")

        # 規則：frontmatter
        fm, body = parse_frontmatter(text)
        if fm is None:
            err(path, "缺少 YAML frontmatter")
            fm, body = {}, text
        else:
            required = ["title", "type", "created"]
            if path.parent != LOG_DIR:
                required.append("updated")
            if not is_nav(name, path):
                required += ["tags", "sources"]
            for key in required:
                if key not in fm:
                    err(path, f"frontmatter 缺少 `{key}`")
            ptype = fm.get("type", "")
            if ptype and ptype not in VALID_TYPES:
                err(path, f"type `{ptype}` 不在允許值內")
            expected = TYPE_BY_DIR.get(folder)
            if expected and ptype and ptype != expected:
                err(path, f"放在 {folder}/ 但 type 是 `{ptype}`（應為 `{expected}`）")
            for key in ("created", "updated"):
                if key in fm and not DATE.match(fm[key]):
                    err(path, f"`{key}` 不是 YYYY-MM-DD 格式")
            if fm.get("created") and fm.get("updated") and fm["updated"] < fm["created"]:
                err(path, "`updated` 早於 `created`")
            if ptype == "source":
                for key in ("raw", "author", "source_type"):
                    if not fm.get(key):
                        err(path, f"來源摘要 frontmatter 缺少 `{key}`")
                st = fm.get("source_type")
                if st and st not in VALID_SOURCE_TYPES:
                    err(path, f"source_type `{st}` 不在允許值內")
                raw = fm.get("raw")
                if raw and not (ROOT / raw).is_file():
                    err(path, f"`raw: {raw}` 指向的檔案不存在")

            # 規則：必要段落
            headings = set(re.findall(r"^##\s+(.+?)\s*$", body, re.M))
            for sec in REQUIRED_SECTIONS.get(ptype, []):
                if sec not in headings:
                    err(path, f"缺少必要段落「## {sec}」")

            # 規則（WARN）：內容段落要能追溯到來源，或標明是推論
            if ptype in CITE_TYPES:
                for sec, content in uncited_sections(body):
                    warn(path, f"「## {sec}」沒有引用任何來源摘要頁（[[src-…]]），也沒有標「推論」")

        # 規則：連結不可斷掉；順便收集入站連結
        for raw_link in LINK.findall(strip_code(text)):
            target = link_target(raw_link)
            if not target:
                continue
            if target not in pages:
                err(path, f"斷掉的連結 [[{target}]]")
            elif target != name:
                inbound[target].add(name)

    # 規則：不可有孤兒頁（index、log 的連結不算，因為它們本來就列出所有頁面）
    nav_names = {n for n, p in pages.items() if is_nav(n, p)}
    for name, path in pages.items():
        if name in nav_names or name == "overview":
            continue
        real = inbound[name] - nav_names
        if not real:
            err(path, "孤兒頁：除了 index/log 之外沒有任何頁面連到這裡")

    check_index(pages, texts)
    check_logs(pages, texts)
    check_raw()

    # 輸出
    total = len(pages)
    print(f"檢查了 {total} 個 wiki 頁面\n")
    for e in errors:
        print(f"ERROR  {e}")
    for w in warnings:
        print(f"WARN   {w}")
    if not errors and not warnings:
        print("全部通過")
    else:
        print(f"\n{len(errors)} 個 ERROR，{len(warnings)} 個 WARN")
    return 1 if errors else 0


def check_index(pages, texts):
    path = WIKI / "index.md"
    if "index" not in texts:
        err(path, "找不到 index.md")
        return
    text = texts["index"]
    listed = []
    section = None
    by_section = defaultdict(list)
    for line in text.split("\n"):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = re.match(r"^- \[\[([^\]]+?)\]\]", line)
        if m and section:
            target = link_target(m.group(1))
            listed.append(target)
            by_section[section].append(target)

    content_pages = {n for n, p in pages.items() if not is_nav(n, p)}
    for n in sorted(content_pages - set(listed)):
        err(path, f"漏列 [[{n}]]")
    for n in sorted(set(listed) - content_pages):
        err(path, f"列了不存在的頁面 [[{n}]]")
    dup = {n for n in listed if listed.count(n) > 1}
    for n in sorted(dup):
        err(path, f"[[{n}]] 被列了不只一次")

    m = re.search(r"頁面總數：(\d+)", text)
    if not m:
        err(path, "頂端缺少「頁面總數：N」")
    elif int(m.group(1)) != len(content_pages):
        err(path, f"頁面總數寫 {m.group(1)}，實際是 {len(content_pages)}")
    if "最後更新" not in text:
        err(path, "頂端缺少「最後更新」日期")

    for sec, names in by_section.items():
        if names != sorted(names):
            warn(path, f"「{sec}」一節沒有依檔名字母排序")


def check_logs(pages, texts):
    hub = WIKI / "log.md"
    if "log" not in texts:
        err(hub, "找不到 log.md（月份入口頁）")
        return
    if re.search(r"^## \[", texts["log"], re.M):
        err(hub, "log.md 只是入口頁，紀錄要寫進 wiki/logs/log-YYYY-MM.md")
    hub_links = {link_target(l) for l in LINK.findall(strip_code(texts["log"]))}

    months = []
    for name, path in sorted(pages.items()):
        if path.parent != LOG_DIR:
            continue
        m = LOG_FILE_NAME.match(name)
        if not m:
            err(path, "月份紀錄檔名要是 `log-YYYY-MM.md`")
            continue
        months.append((name, path, m.group(1)))
        if name not in hub_links:
            err(hub, f"入口頁沒有列出 [[{name}]]")

    prev_last = ""
    for i, (name, path, month) in enumerate(months):
        text = texts[name]
        for n, line in enumerate(text.split("\n"), 1):
            if line.startswith("## ") and not LOG_HEADER.match(line):
                err(path, f"第 {n} 行標題格式不符 `## [YYYY-MM-DD HH:MM] 類型 | 標題`：{line}")
        stamps = re.findall(r"^## \[(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)\]", text, re.M)
        for st in stamps:
            if not st.startswith(month):
                err(path, f"紀錄 [{st}] 不屬於 {month}，應寫進對應月份的檔")
        if stamps != sorted(stamps) or (stamps and stamps[0] < prev_last):
            err(path, "紀錄沒有依時間往後排列")
        if stamps:
            prev_last = stamps[-1]

        rel_path = rel(path)
        latest = i == len(months) - 1
        if latest:
            # 規則：當月的檔只能往後追加——和 HEAD 相比不可刪改舊行
            diff = git("diff", "HEAD", "--unified=0", "--", rel_path)
            if diff:
                removed = [
                    l for l in diff.split("\n")
                    if l.startswith("-") and not l.startswith("---") and l[1:].strip()
                ]
                if removed:
                    err(path, f"改寫或刪除了舊紀錄（{len(removed)} 行），log 只能往後追加")
        elif git("cat-file", "-e", f"HEAD:{rel_path}") is not None:
            # 規則：過去月份的檔整份不可再動
            if git("diff", "HEAD", "--quiet", "--", rel_path) is None:
                err(path, "過去月份的紀錄檔被修改了（只能寫進最新月份的檔）")

    # 規則：已 commit 的月份檔不可被刪除
    tracked = git("ls-tree", "-r", "--name-only", "HEAD", "--", "wiki/logs/")
    for f in (tracked or "").split():
        if not (ROOT / f).is_file():
            err(ROOT / f, "已 commit 的月份紀錄檔被刪除了")


def check_raw():
    raw_dir = ROOT / "raw"
    for p in sorted(raw_dir.iterdir()) if raw_dir.is_dir() else []:
        if p.is_file() and p.name != ".gitkeep" and not RAW_NAME.match(p.name):
            err(p, "檔名不符 `YYYY-MM-DD-slug.副檔名`")

    # 規則：raw/ 不可修改——工作區不可有修改或刪除
    status = git("status", "--porcelain", "--", "raw/")
    if status:
        for line in status.splitlines():
            code, name = line[:2], line[3:]
            if "M" in code or "D" in code:
                err(ROOT / name.strip('"'), "raw/ 裡的檔案被修改或刪除（raw/ 不可修改）")
    # 歷史中也不可有修改或刪除 raw/ 檔案的 commit
    hist = git("log", "--diff-filter=MD", "--name-only", "--format=%h", "--", "raw/")
    if hist and hist.strip():
        err(raw_dir, "git 歷史中有修改或刪除 raw/ 檔案的 commit：" + " ".join(hist.split()))


if __name__ == "__main__":
    sys.exit(main())
