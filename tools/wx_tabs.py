# -*- coding: utf-8 -*-
"""公众号内容分析：区分「已通知内容」/「未开启通知内容」两个 tab"""
import datetime as dt
import io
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

TABS = ["全部", "已通知内容", "未开启通知内容"]


def grab(page):
    rows = []
    for tr in page.query_selector_all("table tr"):
        cells = [(td.inner_text() or "").strip().replace("\n", " ")
                 for td in tr.query_selector_all("td,th")]
        cells = [c for c in cells if c]
        if cells:
            rows.append(" | ".join(cells))
    return rows


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=False,
            viewport={"width": 1500, "height": 1000})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://mp.weixin.qq.com/", wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        m = re.search(r"token=(\d+)", page.url)
        if not m:
            print("❌ 登录态过期", flush=True)
            ctx.close()
            return 1
        tk = m.group(1)
        u = ("https://mp.weixin.qq.com/misc/appmsganalysis?action=report&type=daily_v2"
             "&begin_date=20260901&end_date=20261014&token=%s&lang=zh_CN" % tk)
        page.goto(u, wait_until="domcontentloaded", timeout=60000)
        time.sleep(7)

        for tab in TABS:
            try:
                el = page.query_selector("text=%s" % tab)
                if el:
                    el.click()
                    time.sleep(5)
                rows = grab(page)
                print("=" * 70)
                print("TAB:", tab, "→", len(rows), "行", flush=True)
                for r in rows:
                    print("   ", r[:230], flush=True)
                page.screenshot(path=os.path.join(OUT, "tab_%s.png" % tab), full_page=True)
            except Exception as e:
                print("TAB", tab, "ERR", e, flush=True)
        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
