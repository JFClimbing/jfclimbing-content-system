# -*- coding: utf-8 -*-
"""公众号：抓「内容分析」的阅读数据 + 文章列表"""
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


def main():
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=True,
            viewport={"width": 1500, "height": 950})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        # 1) 先拿 token
        page.goto("https://mp.weixin.qq.com/", wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        m = re.search(r"token=(\d+)", page.url)
        if not m:
            print("❌ 没拿到 token —— 登录态可能过期，请重跑 wx_login.py", flush=True)
            ctx.close()
            return 1
        tk = m.group(1)
        print("token =", tk, flush=True)

        # 2) 内容分析（多候选入口），存原始 HTML
        cands = [
            ("analysis_all", f"https://mp.weixin.qq.com/misc/appmsganalysis?action=all&token={tk}&lang=zh_CN"),
            ("analysis_all_b", f"https://mp.weixin.qq.com/misc/appmsganalysis?action=all&begin=0&count=20&token={tk}&lang=zh_CN"),
            ("analysis_user", f"https://mp.weixin.qq.com/misc/useranalysis?action=all&token={tk}&lang=zh_CN"),
            ("appmsg_list", f"https://mp.weixin.qq.com/cgi-bin/appmsg?begin=0&count=20&type=9&action=list_ex&token={tk}&lang=zh_CN"),
        ]
        for tag, u in cands:
            try:
                page.goto(u, wait_until="domcontentloaded", timeout=60000)
                time.sleep(6)
                html = page.content()
                with open(os.path.join(OUT, f"{tag}.html"), "w", encoding="utf-8") as f:
                    f.write(html)
                txt = ""
                try:
                    txt = page.inner_text("body")
                except Exception:
                    pass
                with open(os.path.join(OUT, f"{tag}.txt"), "w", encoding="utf-8") as f:
                    f.write(txt)
                hits = [k for k in ("read_num", "阅读", "分享", "在看", "点赞", "app_msg_list", "list_ex")
                        if k in html]
                print(f"  {tag}: html={len(html)} text={len(txt)} 命中={hits}", flush=True)
                try:
                    page.screenshot(path=os.path.join(OUT, f"{tag}.png"))
                except Exception:
                    pass
            except Exception as e:
                print(f"  {tag}: ERR {e}", flush=True)

        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
