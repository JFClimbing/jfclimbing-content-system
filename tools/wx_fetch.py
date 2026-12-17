# -*- coding: utf-8 -*-
"""公众号后台：文章列表 + 多区间数据导出 + 页面 dump（登录态复用 .auth-wx）

用法：python tools/wx_fetch.py [--headless]
"""
import datetime as dt
import io
import json
import os
import re
import sys
import time

import argparse

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROFILE = os.path.join(ROOT, ".auth-wx")
OUT = os.path.join(ROOT, "data", "wechat", "raw_%s" % dt.date.today().isoformat())

RANGES = [
    ("20230101", "20231231"),
    ("20240101", "20241231"),
    ("20250101", "20251231"),
    ("20260101", "20260831"),
    ("20260901", dt.date.today().strftime("%Y%m%d")),
]


def dump(page, name, outdir):
    info = {"url": page.url, "title": page.title()}
    try:
        info["text"] = page.inner_text("body")[:80000]
    except Exception as e:
        info["text"] = "ERR %s" % e
    with open(os.path.join(outdir, "%s.json" % name), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=1)
    try:
        page.screenshot(path=os.path.join(outdir, "%s.png" % name), full_page=True)
    except Exception:
        pass
    print("   dump %s (%d 字)" % (name, len(info.get("text") or "")), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--headless", action="store_true")
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=args.headless,
            viewport={"width": 1500, "height": 1000})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://mp.weixin.qq.com/", wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        m = re.search(r"token=(\d+)", page.url)
        if not m:
            print("❌ 登录态过期（请先跑 wx_login.py 扫码）", flush=True)
            ctx.close()
            return 1
        tk = m.group(1)
        print("token =", tk, flush=True)

        # 1) 全部文章列表（翻页）
        allmsgs, seen = [], set()
        begin = 0
        while begin <= 300:
            u = ("https://mp.weixin.qq.com/cgi-bin/appmsg?begin=%d&count=20&type=9"
                 "&action=list_ex&token=%s&lang=zh_CN" % (begin, tk))
            try:
                page.goto(u, wait_until="domcontentloaded", timeout=60000)
                time.sleep(3)
                d = json.loads(page.inner_text("body"))
                got = d.get("app_msg_list", [])
                fresh = [g for g in got if g.get("aid") not in seen]
                for g in fresh:
                    seen.add(g.get("aid"))
                allmsgs += fresh
                print("  appmsg begin=%d → %d 条（新增 %d，总 %d，总条数 %s）"
                      % (begin, len(got), len(fresh), len(allmsgs), d.get("app_msg_cnt")), flush=True)
                if not got or not fresh:
                    break
            except Exception as e:
                print("  appmsg begin=%d ERR %s" % (begin, e), flush=True)
                break
            begin += 20
        fp = os.path.join(OUT, "wx_all_articles.json")
        json.dump(allmsgs, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("  💾 %s  共 %d 条" % (fp, len(allmsgs)), flush=True)

        # 2) 数据明细导出（5 个区间）
        for bd, ed in RANGES:
            args = json.dumps({"begin_date": int(bd), "end_date": int(ed)}, separators=(",", ":"))
            u = ("https://mp.weixin.qq.com/misc/datacubequery?action=query_download"
                 "&busi=3&tmpl=19&args=%s&token=%s&lang=zh_CN" % (args, tk))
            try:
                r = ctx.request.get(u, timeout=90000)
                body = r.body()
                print("  export %s-%s → HTTP %d  %d bytes" % (bd, ed, r.status, len(body)), flush=True)
                if r.status == 200 and len(body) > 1000:
                    open(os.path.join(OUT, "wx_export_%s_%s.xls" % (bd, ed)), "wb").write(body)
            except Exception as e:
                print("  export ERR", e, flush=True)

        # 3) 内容分析 / 用户分析页面
        try:
            page.goto("https://mp.weixin.qq.com/misc/appmsganalysis?action=all&token=%s&lang=zh_CN" % tk,
                      wait_until="domcontentloaded", timeout=60000)
            time.sleep(8)
            dump(page, "wx_analysis_all", OUT)
        except Exception as e:
            print("  analysis ERR", e, flush=True)
        try:
            page.goto("https://mp.weixin.qq.com/misc/useranalysis?token=%s&lang=zh_CN" % tk,
                      wait_until="domcontentloaded", timeout=60000)
            time.sleep(8)
            dump(page, "wx_user", OUT)
        except Exception as e:
            print("  user ERR", e, flush=True)

        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
