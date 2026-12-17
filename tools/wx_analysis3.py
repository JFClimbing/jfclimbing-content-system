# -*- coding: utf-8 -*-
"""公众号：翻页取全部文章列表 + 多区间导出数据明细"""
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

RANGES = [
    ("20260101", "20260831"),
    ("20240101", "20241231"),
    ("20230101", "20231231"),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=True,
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
        print("token =", tk, flush=True)

        allmsgs = []
        for begin in (0, 20, 40):
            u = ("https://mp.weixin.qq.com/cgi-bin/appmsg?begin=%d&count=20&type=9"
                 "&action=list_ex&token=%s&lang=zh_CN" % (begin, tk))
            try:
                page.goto(u, wait_until="domcontentloaded", timeout=60000)
                time.sleep(3)
                txt = page.inner_text("body")
                d = json.loads(txt)
                got = d.get("app_msg_list", [])
                allmsgs += got
                print("  begin=%d → %d 条 (总计 %s)" % (begin, len(got), d.get("app_msg_cnt")), flush=True)
            except Exception as e:
                print("  begin=%d ERR %s" % (begin, e), flush=True)
        fp = os.path.join(OUT, "wx_all_articles.json")
        json.dump(allmsgs, open(fp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("  💾 %s  共 %d 条" % (fp, len(allmsgs)), flush=True)

        for bd, ed in RANGES:
            args = json.dumps({"begin_date": int(bd), "end_date": int(ed)}, separators=(",", ":"))
            u = ("https://mp.weixin.qq.com/misc/datacubequery?action=query_download"
                 "&busi=3&tmpl=19&args=%s&token=%s&lang=zh_CN" % (args, tk))
            try:
                r = ctx.request.get(u, timeout=60000)
                body = r.body()
                print("  export %s-%s → HTTP %d  %d bytes" % (bd, ed, r.status, len(body)), flush=True)
                if r.status == 200 and len(body) > 1000:
                    fp = os.path.join(OUT, "wx_export_%s_%s.xls" % (bd, ed))
                    open(fp, "wb").write(body)
                    print("     💾", fp, flush=True)
            except Exception as e:
                print("  export ERR", e, flush=True)

        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
