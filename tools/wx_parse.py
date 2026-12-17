# -*- coding: utf-8 -*-
"""解析公众号「内容分析」导出的 .xls → JSON + 控制台概览"""
import glob
import json
import os
import sys

import xlrd

ROOT = r"D:\骄峰运营\data\wechat"
NEW = os.path.join(ROOT, "raw_2026-10-19")
OLD = os.path.join(ROOT, "raw_2026-10-14")


def read_book(path):
    book = xlrd.open_workbook(path)
    out = []
    for sh in book.sheets():
        for r in range(sh.nrows):
            vals = []
            for c in range(sh.ncols):
                v = sh.cell_value(r, c)
                if isinstance(v, float) and v == int(v):
                    v = int(v)
                vals.append(v)
            out.append(vals)
    return out


def main():
    files = sorted(glob.glob(os.path.join(NEW, "wx_export_*.xls")))
    print("FILES:", [(os.path.basename(f), os.path.getsize(f)) for f in files])
    first = read_book(files[0])
    print("\n=== 前 4 行结构 (%s) ===" % os.path.basename(files[0]))
    for row in first[:4]:
        print(row)

    records = []
    for f in files:
        for row in read_book(f):
            if not row or not any(isinstance(v, str) and v.strip() for v in row):
                continue
            records.append({"file": os.path.basename(f), "row": row})

    # 找表头行：含「内容标题」
    header = None
    data = []
    for rec in records:
        row = rec["row"]
        if any(isinstance(v, str) and ("内容标题" in v or "标题" in v) and len(v) < 20 for v in row) and header is None:
            header = row
            continue
        if header is not None:
            data.append(row)

    print("\nHEADER:", header)
    print("DATA ROWS:", len(data))

    if header:
        cols = {str(v).strip(): i for i, v in enumerate(header) if str(v).strip()}
        print("COLS:", json.dumps(cols, ensure_ascii=False))

        def g(row, *names):
            for n in names:
                for k, i in cols.items():
                    if n in k and i < len(row):
                        return row[i]
            return ""

        rows = []
        for row in data:
            d = {
                "title": g(row, "内容标题"),
                "date": g(row, "发表时间"),
                "read_people": g(row, "总阅读人数"),
                "read_times": g(row, "总阅读次数"),
                "share_people": g(row, "总分享人数"),
                "share_times": g(row, "总分享次数"),
                "follow_after": g(row, "阅读后关注人数"),
                "delivered": g(row, "送达人数"),
                "msg_reads": g(row, "公众号消息阅读次数"),
                "deliver_rate": g(row, "送达阅读率"),
                "first_share": g(row, "首次分享次数"),
                "share_reads": g(row, "分享产生阅读次数"),
                "first_share_rate": g(row, "首次分享率"),
                "per_share_reads": g(row, "每次分享带来阅读次数"),
                "finish_rate": g(row, "阅读完成率"),
                "url": g(row, "内容url"),
            }
            rows.append(d)

        rows.sort(key=lambda d: str(d["date"]), reverse=True)
        fp = os.path.join(NEW, "wx_export_all.json")
        json.dump(rows, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\n💾", fp, len(rows), "条")
        print("\n=== 全部 %d 条（按发表时间倒序）===" % len(rows))
        for d in rows:
            print("%-10s | %-28s | 次数 %-6s | 人数 %-6s | 送达 %-5s | 分享 %-4s | 完读 %-6s"
                  % (str(d["date"])[:10], str(d["title"])[:28], d["read_times"], d["read_people"],
                     d["delivered"], d["share_times"], d["finish_rate"]))

        # 按年份汇总
        years = {}
        for d in rows:
            y = str(d["date"])[:4]
            v = years.setdefault(y, {"n": 0, "times": 0, "people": 0})
            v["n"] += 1
            for k in ("times", "people"):
                pass
            try:
                v["times"] += int(float(d["read_times"] or 0))
            except Exception:
                pass
            try:
                v["people"] += int(float(d["read_people"] or 0))
            except Exception:
                pass
        print("\n=== 按年汇总 ===")
        for y in sorted(years):
            v = years[y]
            avg = round(v["times"] / v["n"], 1) if v["n"] else 0
            print("%s: %d 篇 | 阅读次数 %d | 阅读人数 %d | 篇均 %.1f"
                  % (y, v["n"], v["times"], v["people"], avg))

        # 与 10-14 快照对比
        oldf = os.path.join(OLD, "wx_export_20260901_20261014.xls")
        if os.path.exists(oldf):
            oldrows = []
            hdr = None
            for row in read_book(oldf):
                if any(isinstance(v, str) and "内容标题" in v for v in row):
                    hdr = row
                    continue
                if hdr is not None and any(isinstance(v, str) and v.strip() for v in row):
                    oldrows.append(row)
            oldcols = {str(v).strip(): i for i, v in enumerate(hdr) if str(v).strip()}
            oldmap = {}
            for row in oldrows:
                t = ""
                for k, i in oldcols.items():
                    if "内容标题" in k:
                        t = row[i]
                oldmap[str(t).strip()] = row
            print("\n=== 与 10-14 快照对比（2026-09 区间）===")
            for d in rows:
                if str(d["date"])[:7] not in ("2026-09", "2026-10", "2026/09", "2026/10"):
                    continue
                t = str(d["title"]).strip()
                if t in oldmap:
                    orow = oldmap[t]
                    o_times = orow[oldcols.get("总阅读次数", 3)]
                    o_people = orow[oldcols.get("总阅读人数", 2)]
                    same = (str(o_times) == str(d["read_times"]))
                    print("  %-26s 旧 %s/%s → 新 %s/%s %s"
                          % (t[:26], o_people, o_times, d["read_people"], d["read_times"],
                             "" if same else "⚠️变化"))
                else:
                    print("  %-26s 新增（10-14 后发表） 阅读次数 %s" % (t[:26], d["read_times"]))


if __name__ == "__main__":
    main()
