# -*- coding: utf-8 -*-
"""
md -> HTML（A4 打印排版）转换器，配合系统 Edge headless 打印成 PDF。

用法：
  python md2pdf.py <src.md> <out.html> [title]

然后（PowerShell，必须 Start-Process -Wait，否则 PDF 会 FAILED）：
  Start-Process -FilePath "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe" -Wait -ArgumentList @(
    "--headless=new","--disable-gpu","--no-first-run","--no-pdf-header-footer",
    "--user-data-dir=$env:TEMP\\edgehl","--print-to-pdf=<dst.pdf>","file:///<out.html>")

支持：标题 / 表格 / 引用 / 无序+有序列表 / 复选框 / 围栏代码 / 分隔线 / 行内 **粗体** `代码` 链接
      + 单元格里的 <br>（会换成真正的换行）
"""
import html
import os
import re
import sys


def inline(t: str) -> str:
    t = html.escape(t, quote=False)
    # 允许 md 里手写 <br> 当换行用（转义后还原）
    t = re.sub(r"&lt;br\s*/?&gt;", "<br/>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", r"\1", t)
    return t


def convert(md: str) -> str:
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if s.startswith("```"):
            buf = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            out.append("<pre>" + html.escape("\n".join(buf)) + "</pre>")
            continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = ["<table><thead><tr>"]
            t += ["<th>%s</th>" % inline(c) for c in header]
            t.append("</tr></thead><tbody>")
            for r in rows:
                if re.match(r"^[\s\-:|]+$", "".join(r)):
                    continue
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue
        if re.match(r"^-{3,}$", s):
            out.append("<hr/>"); i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", s)
        if m:
            lv = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lv, inline(m.group(2)), lv))
            i += 1; continue
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote>" + "<br/>".join(inline(b) for b in buf if b) + "</blockquote>")
            continue
        ordered = bool(re.match(r"^\d+\.\s+", s))
        if ordered or re.match(r"^[-*]\s+", s):
            items = []
            while i < n:
                cur = lines[i].strip()
                if ordered and re.match(r"^\d+\.\s+", cur):
                    items.append(re.sub(r"^\d+\.\s+", "", cur))
                elif (not ordered) and re.match(r"^[-*]\s+", cur):
                    items.append(re.sub(r"^[-*]\s+", "", cur))
                else:
                    break
                i += 1
            tag = "ol" if ordered else "ul"
            lis = []
            for it in items:
                d = re.match(r"^\[([ xX])\]\s*(.*)$", it)
                if d:
                    mark = "&#9745;" if d.group(1).lower() == "x" else "&#9744;"
                    lis.append("<li class='ck'>%s %s</li>" % (mark, inline(d.group(2))))
                else:
                    lis.append("<li>%s</li>" % inline(it))
            out.append("<%s>%s</%s>" % (tag, "".join(lis), tag))
            continue
        if s == "":
            i += 1; continue
        out.append("<p>%s</p>" % inline(s))
        i += 1
    return "\n".join(out)


TPL = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<title>__TITLE__</title><style>
@page { size: A4; margin: 14mm 12mm; }
* { box-sizing: border-box; }
body { font-family: "Microsoft YaHei", "Segoe UI Emoji", "Segoe UI Symbol", sans-serif;
       font-size: 13px; line-height: 1.7; color: #1a1a1a; margin: 0; }
h1 { font-size: 21px; margin: 0 0 14px; padding-bottom: 8px;
     border-bottom: 3px solid #2a6f4e; color: #14532d; page-break-after: avoid; }
h2 { font-size: 17px; margin: 22px 0 10px; padding-left: 9px;
     border-left: 5px solid #2a6f4e; color: #14532d; page-break-after: avoid; }
h3 { font-size: 15px; margin: 18px 0 8px; color: #1f4d3a; page-break-after: avoid; }
h4, h5, h6 { font-size: 13.5px; margin: 14px 0 6px; color: #333; page-break-after: avoid; }
p { margin: 7px 0; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 12px; }
th, td { border: 1px solid #b9c6bf; padding: 5px 7px; text-align: left;
         vertical-align: top; word-break: break-word; }
th { background: #e8f2ec; font-weight: 700; }
tr { page-break-inside: avoid; }
thead { display: table-header-group; }
blockquote { margin: 10px 0; padding: 8px 12px; background: #f6f8f6;
             border-left: 4px solid #9ec5ae; color: #33473c; }
pre { background: #f4f5f4; border: 1px solid #d8ded9; border-radius: 4px;
      padding: 9px 11px; font-family: Consolas, "Courier New", monospace;
      font-size: 11.5px; line-height: 1.6; white-space: pre-wrap;
      word-break: break-word; page-break-inside: avoid; }
code { background: #eef1ee; padding: 1px 4px; border-radius: 3px;
       font-family: Consolas, "Courier New", monospace; font-size: 12px; }
pre code { background: none; padding: 0; }
ul, ol { margin: 7px 0; padding-left: 22px; }
li { margin: 3px 0; }
li.ck { list-style: none; margin-left: -16px; }
hr { border: none; border-top: 1px dashed #c3ccc6; margin: 18px 0; }
strong { color: #0f3d27; }
</style></head><body>
__BODY__
</body></html>"""


def build(src: str, out: str, title: str) -> int:
    with open(src, "r", encoding="utf-8") as f:
        md = f.read()
    body = convert(md)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TPL.replace("__TITLE__", title).replace("__BODY__", body))
    return os.path.getsize(out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, out = sys.argv[1], sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else os.path.basename(src)
    size = build(src, out, title)
    safe = out.encode("ascii", "replace").decode("ascii")
    print("OK %s (%d bytes)" % (safe, size))
