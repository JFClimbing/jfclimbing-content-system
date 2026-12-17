# -*- coding: utf-8 -*-
"""
capcut_fill.py —— 把「剪映脚本表」md 里的某一张表，自动灌进剪映网页版脚本编辑器

原理（2026-10-12 逆向确认）：
  剪映脚本编辑器 = Arco Table + WASM(scriptor)。
  没有"导入脚本文件"功能，唯一的「导入剪辑」是把脚本+素材推给剪映客户端。
  但每个可编辑单元格都是 <div class="lv_etable-input" contenteditable="plaintext-only">，
  失焦(onBlur)时提交。所以可以用浏览器自动化逐格填。

  列 → DOM：
    大纲      td.paragraph > .lv_etable-input
    分镜描述  td.fragment_text > .lv_etable-input
    已拍摄片段 td(media)        —— 跳过（只能挂素材）
    台词文案  td.lv_script-text-line > .lv_etable-input
    备注      行内其余带 .lv_etable-input 的 td

用法：
  python capcut_fill.py --md <md路径> --table T1 [--url <草稿URL>] [--limit N] [--dry-run]

本机固定事实：PATH 里没有 python/playwright；浏览器只能用系统 Edge。
"""
import argparse
import io
import json
import os
import re
import sys
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

DEFAULT_MD = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\ops-manual\野攀从0到结组_剪映脚本表_v1.md"
DEFAULT_URL = "https://www.capcut.cn/script-editor/CDC8B6AB-F1JV-XQWS-P9V2-9CUOVV0OK4JA"
PROFILE = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\.auth-capcut"
TMP = os.environ.get("TEMP", ".")

HEAD_RE = re.compile(r"^(#{1,4})\s+(.*)$")
ROW_SPLIT = re.compile(r"(?<!\\)\|")


# ---------------- markdown 解析 ----------------
def clean(text):
    t = text.strip()
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("**", "").replace("`", "")
    t = re.sub(r"[ \t]+\n", "\n", t)
    return t.strip()


def parse_tables(path):
    """返回 [{'heading': str, 'header': [...], 'rows': [[...], ...]}]"""
    lines = open(path, encoding="utf-8").read().splitlines()
    out = []
    heading = ""
    i = 0
    while i < len(lines):
        m = HEAD_RE.match(lines[i])
        if m:
            heading = m.group(2).strip()
            i += 1
            continue
        if lines[i].strip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            if len(block) >= 2 and set(block[1].replace("|", "").replace("-", "").replace(":", "").strip()) <= set():
                cells = [clean(c) for c in ROW_SPLIT.split(block[0].strip().strip("|"))]
                rows = []
                for b in block[2:]:
                    rows.append([clean(c) for c in ROW_SPLIT.split(b.strip().strip("|"))])
                out.append({"heading": heading, "header": cells, "rows": rows})
            continue
        i += 1
    return out


def pick_table(tables, key):
    cands = [t for t in tables if key in t["heading"] or key in " ".join(t["header"])]
    if not cands:
        cands = [t for t in tables if "分镜描述" in " ".join(t["header"])]
    if not cands:
        raise SystemExit("找不到匹配的表: %s" % key)
    # 标题里含 key 的优先
    exact = [t for t in cands if key in t["heading"]]
    t = exact[0] if exact else cands[0]
    print("[fill] 选中表:", t["heading"], "| 行数:", len(t["rows"]))
    return t


def to_rows(table, limit=None):
    """md 行 → [(大纲, 分镜, 台词, 备注)]，去掉 01 序号只留时间码"""
    out = []
    for r in table["rows"]:
        r = (r + [""] * 5)[:5]
        outline = r[0]
        parts = [p.strip() for p in outline.split("\n") if p.strip()]
        outlines = [p for p in parts if not re.fullmatch(r"\d{1,3}", p)]
        outline_txt = "\n".join(outlines) if outlines else outline
        out.append((outline_txt, r[1], r[3], r[4]))
    return out[:limit] if limit else out


# ---------------- 浏览器 ----------------
DUMP_ROWS_JS = r"""
() => {
  const rows = [...document.querySelectorAll('tr.arco-table-tr')];
  return rows.map((tr, ri) => {
    const tds = [...tr.querySelectorAll(':scope > td')];
    return { ri, cells: tds.map((td, ci) => {
      const inp = td.querySelector('.lv_etable-input');
      return { ci, cls: (td.className || '').toString(),
               hasInput: !!inp, text: inp ? (inp.innerText || '') : '' };
    })};
  });
}
"""


def dump_rows(page):
    return page.evaluate(DUMP_ROWS_JS)


def find_td(row, kind):
    """kind: paragraph | fragment_text | line | note"""
    for c in row["cells"]:
        toks = c["cls"].split()
        if kind == "paragraph" and "paragraph" in toks and "after-paragraph" not in toks:
            return c
        if kind == "fragment_text" and "fragment_text" in toks:
            return c
        if kind == "line" and "lv_script-text-line" in toks:
            return c
        if kind == "note" and c["hasInput"] and "fragment_text" not in toks \
                and "lv_script-text-line" not in toks and "paragraph" not in toks:
            return c
    return None


def set_cell(page, tr_idx, td_idx, text):
    sel = "tr.arco-table-tr >> nth=%d >> td >> nth=%d >> .lv_etable-input" % (tr_idx, td_idx)
    loc = page.locator(sel).first
    loc.scroll_into_view_if_needed(timeout=8000)
    loc.click(timeout=8000)
    page.keyboard.press("Control+a")
    page.keyboard.press("Delete")
    if text:
        page.keyboard.insert_text(text)
    time.sleep(0.15)
    page.mouse.click(720, 60)          # 点空白处失焦 → 提交
    time.sleep(0.25)


def para_rows(page):
    """只要含 td.paragraph 的行（大纲行），Arco 会混入 measure 空行，必须过滤"""
    return [r for r in dump_rows(page) if find_td(r, "paragraph")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", default=DEFAULT_MD)
    ap.add_argument("--table", default="T1")
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    tables = parse_tables(args.md)
    print("[fill] md 里共 %d 张表" % len(tables))
    table = pick_table(tables, args.table)
    rows = to_rows(table, args.limit or None)
    print("[fill] 待填 %d 行" % len(rows))
    for i, r in enumerate(rows[:3], 1):
        print("   %02d | 大纲=%r | 分镜=%r | 台词=%r | 备注=%r" %
              (i, r[0][:26], r[1][:26], r[2][:26], r[3][:26]))
    if args.dry_run:
        return 0

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=False,
            viewport={"width": 1440, "height": 900})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_selector(".lv_etable-input", timeout=60000)
        for _ in range(3):
            try:
                el = page.query_selector("text=跳过")
                if el and el.is_visible():
                    el.click(); time.sleep(1)
                else:
                    break
            except Exception:
                break
        time.sleep(2)

        need = len(rows)

        def para_count():
            return len(para_rows(page))

        guard = 0
        while para_count() < need and guard < 40:
            guard += 1
            before = para_count()
            btn = page.query_selector("button:has-text('添加')")
            if not btn:
                print("[fill] 找不到「添加 行」按钮，停"); break
            btn.click()
            time.sleep(1.2)
            clicked = False
            for sel in (".arco-dropdown-menu-item", ".arco-select-option", ".arco-menu-item",
                        ".arco-dropdown .arco-btn"):
                for el in page.query_selector_all(sel):
                    try:
                        if el.is_visible():
                            el.click(); clicked = True; break
                    except Exception:
                        pass
                if clicked:
                    break
            if not clicked:
                try:
                    page.keyboard.press("Escape")
                except Exception:
                    pass
            time.sleep(0.8)
            if para_count() == before:
                print("[fill] 点了一次没加行，停"); break
        print("[fill] 行数就绪:", para_count(), "/ 需要", need)

        for i, (outline, shot, line, note) in enumerate(rows):
            rs = para_rows(page)
            if i >= len(rs):
                print("[fill] 第 %d 行不存在，跳过" % (i + 1)); continue
            row = rs[i]
            for kind, txt in (("paragraph", outline), ("fragment_text", shot),
                              ("line", line), ("note", note)):
                td = find_td(row, kind)
                if not td:
                    print("[fill] 行 %d 缺 %s 单元格" % (i + 1, kind)); continue
                try:
                    set_cell(page, row["ri"], td["ci"], txt)
                except Exception as e:
                    print("[fill] 行 %d %s 填写失败: %s" % (i + 1, kind, e))
            print("[fill] 行 %d/%d 完成" % (i + 1, need))

        time.sleep(2)
        png = os.path.join(TMP, "capcut_filled.png")
        page.screenshot(path=png)
        print("[fill] 截图:", png)
        final = para_rows(page)
        with open(os.path.join(TMP, "capcut_filled.json"), "w", encoding="utf-8") as f:
            json.dump(final, f, ensure_ascii=False, indent=1)
        print("[fill] 填完后大纲行数:", len(final))
        for r in final[:need]:
            para = find_td(r, "paragraph"); fr = find_td(r, "fragment_text")
            ln = find_td(r, "line"); nt = find_td(r, "note")
            print("   %s | %s | %s | %s" % (
                (para["text"][:14] if para else "-").replace("\n", "/"),
                (fr["text"][:20] if fr else "-").replace("\n", "/"),
                (ln["text"][:20] if ln else "-").replace("\n", "/"),
                (nt["text"][:20] if nt else "-").replace("\n", "/")))
        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
