# -*- coding: utf-8 -*-
"""校验生成的 DOCX：结构、段落数、表格数、是否有空表；并导出为 PDF 预览"""
import sys
from docx import Document

P = r"D:\骄峰运营\野攀拍摄_可发微信\结组攀登技术手册_粉丝版_2026-12-13.docx"
d = Document(P)

print("段落数:", len(d.paragraphs))
print("表格数:", len(d.tables))

heads = [p.text for p in d.paragraphs if p.text.strip() and p.runs and p.runs[0].bold and p.runs[0].font.size and p.runs[0].font.size.pt >= 13]
print("\n=== 一级/二级标题 ===")
for h in heads:
    print(" -", h)

print("\n=== 表格明细 ===")
bad = 0
for i, t in enumerate(d.tables):
    rows = len(t.rows); cols = len(t.columns)
    head = " | ".join(c.text.replace("\n", " ")[:14] for c in t.rows[0].cells)
    empty = sum(1 for r in t.rows for c in r.cells if not c.text.strip())
    flag = "  <-- 有空单元格" if empty else ""
    if empty:
        bad += 1
    print(f"[{i}] {rows}行 x {cols}列  首行: {head}{flag}")

print("\n空单元格表格数:", bad)

# 页数粗估 + 文本首尾
full = "\n".join(p.text for p in d.paragraphs if p.text.strip())
print("\n正文总字数:", len(full))
print("开头:", full[:80].replace("\n", " / "))
print("结尾:", full[-80:].replace("\n", " / "))
