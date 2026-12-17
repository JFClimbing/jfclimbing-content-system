# -*- coding: utf-8 -*-
"""
md 脚本表 -> xlsx / tsv 转换器

用途：把 ops-manual/*_剪映脚本表_*.md 里的 markdown 表格，
      拆成「每个标题一张 sheet」的 Excel，另外再导出一份 TSV（可直接粘进剪映脚本编辑器）。

用法：
  python script_table_to_xlsx.py <src.md> <out.xlsx> [out.tsv]

规则：
  - 以 # / ## / ### 开头的行 = 一张表的标题（sheet 名）
  - 紧跟其后的 markdown 表格（连续以 | 开头的行）= 该表内容
  - 第二行是 |---|---| 分隔行，丢弃
  - 单元格里的 <br> 换成换行符（对应剪映表格里的两行）
  - **加粗** / `代码` / [文字](链接) 都还原成纯文字
"""
import re
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    Workbook = None

HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
ROW = re.compile(r"^\s*\|(.*)\|\s*$")
SEP = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
LINK = re.compile(r"\[([^\]]+)\]\([^)]*\)")


def clean(text: str) -> str:
    t = text.strip()
    t = t.replace("<br>", "\n").replace("<br/>", "\n").replace("<br />", "\n")
    t = LINK.sub(r"\1", t)
    t = t.replace("**", "").replace("`", "")
    t = t.replace("&nbsp;", " ")
    return t.strip()


def sheet_name(title: str, used: set) -> str:
    name = re.sub(r"[\\/*?:\[\]]", "", title)
    name = re.sub(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", "", name).strip()
    if "——" in name:
        name = name.split("——")[-1].strip()
    name = re.sub(r"[（(].*$", "", name).strip(" -—·|#")
    name = re.sub(r"^[#\s]+", "", name).strip()
    name = name[:28] or "Sheet"
    base, i = name, 2
    while name in used:
        name = f"{base[:26]}_{i}"
        i += 1
    used.add(name)
    return name


def parse(path: Path):
    """-> [(title, [ [cell,...], ... ]), ...]  第一行是表头"""
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks, title, rows = [], None, []
    header, in_table = None, False

    def flush():
        nonlocal rows, header, in_table
        if title and rows:
            blocks.append((title, ([header] if header else []) + rows))
        rows, header, in_table = [], None, False

    for line in lines:
        m = HEADING.match(line)
        if m:
            flush()
            title = m.group(2).strip()
            continue
        r = ROW.match(line)
        if r:
            if SEP.match(line):
                if header is None and rows:
                    header = rows.pop()
                in_table = True
                continue
            cells = [clean(c) for c in r.group(1).split("|")]
            if in_table:
                rows.append(cells)
            else:
                rows = [cells]          # 暂存为候选表头
            continue
        if in_table:
            flush()                     # 表格结束
            in_table, rows, header = False, [], None
    flush()
    return blocks


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    src, out_xlsx = Path(sys.argv[1]), Path(sys.argv[2])
    out_tsv = Path(sys.argv[3]) if len(sys.argv) > 3 else None

    all_blocks = [b for b in parse(src) if b[1]]
    # 只保留真正的「剪映脚本表」：表头第二列必须是 分镜描述
    blocks = [b for b in all_blocks if len(b[1][0]) > 1 and "分镜描述" in b[1][0][1]]
    if not blocks:
        print("没有解析到剪映脚本表（表头第二列应为 分镜描述）")
        return 1

    if Workbook is None:
        print("openpyxl 不可用，只导 TSV")
    else:
        wb = Workbook()
        wb.remove(wb.active)
        head_fill = PatternFill("solid", fgColor="D9E7F5")
        used = set()
        for title, rows in blocks:
            ws = wb.create_sheet(sheet_name(title, used))
            for r in rows:
                ws.append(r)
            for i, width in enumerate([10, 42, 12, 46, 34], start=1):
                ws.column_dimensions[get_column_letter(i)].width = width
            for c in ws[1]:
                c.font = Font(bold=True)
                c.fill = head_fill
            for row in ws.iter_rows():
                for c in row:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
        out_xlsx.parent.mkdir(parents=True, exist_ok=True)
        wb.save(out_xlsx)
        print(f"OK {out_xlsx}  sheets={len(blocks)}")

    if out_tsv:
        out = []
        for title, rows in blocks:
            out.append(f"### {title}")
            for r in rows:
                out.append("\t".join(x.replace("\n", " ") for x in r))
            out.append("")
        out_tsv.parent.mkdir(parents=True, exist_ok=True)
        out_tsv.write_text("\n".join(out), encoding="utf-8-sig")
        print(f"OK {out_tsv}")

    for title, rows in blocks:
        safe = title.encode("ascii", "replace").decode("ascii")
        print(f"  - {safe}  ({len(rows)-1} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
