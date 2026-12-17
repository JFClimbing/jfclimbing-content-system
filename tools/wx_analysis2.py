# -*- coding: utf-8 -*-
"""公众号内容分析：换日期区间重取（页面是服务端渲染，带 begin_date/end_date 即可）"""
import datetime as dt
import io
import json
import os
import re
import sys
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROFILE = os.path.join(ROOT, ".auth-wx")
OUT = os.path.join(ROOT, "data", "wechat", "raw_%s" % dt.date.today().isoformat())

RANGES = [("20260901", "20261014"), ("20260801", "20261014"), ("20250101", "20251231")]


def table_rows(page):
    """尽量从不同选择器里挖出表格行。"""
    rows = []
    for sel in ["table tr", "div.weui-desktop-table tr", "tr"]:
        try:
            trs = page.query_selector_all(sel)
        except Exception:
            trs = []
        for tr in trs:
            try:
                t = " | ".join((td.inner_text() or "").strip().replace("\n", " ")
                               for td in tr.query_selector_all("td,th"))
                if t.strip(" |"):
                    rows.append(t)
            except Exception:
                pass
        if len(rows) > 3:
            break
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=True,
            viewport={"width": 1500, "height": 1200})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://mp.weixin.qq.com/", wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        m = re.search(r"token=(\d+)", page.url)
        if not m:
            print("❌ 登录态过期", flush=True)
            ctx.close()
            return 1
        tk = m.group(1)
        print("token =", tk, flush=True)

        for bd, ed in RANGES:
            u = ("https://mp.weixin.qq.com/misc/appmsganalysis?action=all"
                 "&begin_date=%s&end_date=%s&token=%s&lang=zh_CN" % (bd, ed, tk))
            try:
                page.goto(u, wait_until="domcontentloaded", timeout=60000)
                time.sleep(6)
                rows = table_rows(page)
                tag = "wx_content_%s_%s" % (bd, ed)
                with open(os.path.join(OUT, tag + ".txt"), "w", encoding="utf-8") as f:
                    f.write("\n".join(rows))
                try:
                    page.screenshot(path=os.path.join(OUT, tag + ".png"), full_page=True)
                except Exception:
                    pass
                print("  %s → %d 行" % (tag, len(rows)), flush=True)
                for r in rows[:12]:
                    print("     ", r[:170], flush=True)
            except Exception as e:
                print("  %s ERR %s" % (bd, e), flush=True)

        # 下载数据明细
        for bd, ed in [("20260901", "20261014"), ("20250101", "20251231")]:
            args = json.dumps({"begin_date": int(bd), "end_date": int(ed)}, separators=(",", ":"))
            u = ("https://mp.weixin.qq.com/misc/datacubequery?action=query_download"
                 "&busi=3&tmpl=19&args=%s&token=%s&lang=zh_CN" % (args, tk))
            try:
                r = ctx.request.get(u, timeout=60000)
                print("  download %s-%s → HTTP %d  %d bytes  %s" % (
                    bd, ed, r.status, len(r.body()),
                    r.headers.get("content-disposition", "")[:120]), flush=True)
                if r.status == 200 and len(r.body()) > 200:
                    ext = ".xls" if b"PK" not in r.body()[:2] else ".xlsx"
                    fp = os.path.join(OUT, "wx_export_%s_%s%s" % (bd, ed, ext))
                    open(fp, "wb").write(r.body())
                    print("     💾", fp, flush=True)
            except Exception as e:
                print("  download ERR", e, flush=True)

        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
