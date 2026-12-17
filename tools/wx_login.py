# -*- coding: utf-8 -*-
"""
微信公众号后台（mp.weixin.qq.com）—— 登录 / 抓数据

用法：
  python wx_login.py --login-only      # 只登录（弹 Edge，扫码），存到 .auth-wx
  python wx_login.py --dump-home       # 登录后 dump 首页 + 内容分析页
  python wx_login.py --articles        # 抓「发表记录」列表
  python wx_login.py --analysis        # 抓「内容分析」

登录态目录：<repo>/.auth-wx  （等同账号密码：不复制、不上传、不提交）
"""
import argparse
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
DATA = os.path.join(ROOT, "data", "wechat")
HOME = "https://mp.weixin.qq.com/"

SESSION_COOKIES = ("slave_sid", "slave_user", "bizuin", "data_bizuin")


def logged_in(ctx, page):
    if "token=" in (page.url or ""):
        return True
    try:
        names = {c.get("name") for c in ctx.cookies()}
        if "slave_sid" in names and "bizuin" in names:
            return True
    except Exception:
        pass
    return False


def wait_login(ctx, page, timeout=1800):
    t0 = time.time()
    last = None
    while time.time() - t0 < timeout:
        if page.url != last:
            print("  url:", page.url, flush=True)
            last = page.url
        if logged_in(ctx, page):
            time.sleep(3)
            if logged_in(ctx, page):
                return True
        time.sleep(2)
    return False


def token_of(page):
    m = re.search(r"token=(\d+)", page.url or "")
    return m.group(1) if m else None


def dump(page, name, outdir):
    """把页面可见文本 + HTML + 截图落盘，便于离线看结构。"""
    info = {"url": page.url, "title": page.title()}
    try:
        info["text"] = page.inner_text("body")[:60000]
    except Exception as e:
        info["text"] = "ERR %s" % e
    p = os.path.join(outdir, "%s.json" % name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=1)
    try:
        page.screenshot(path=os.path.join(outdir, "%s.png" % name))
    except Exception:
        pass
    print("   💾 %s  (%d 字)" % (p, len(info.get("text") or "")), flush=True)
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--login-only", action="store_true")
    ap.add_argument("--dump-home", action="store_true")
    ap.add_argument("--articles", action="store_true")
    ap.add_argument("--analysis", action="store_true")
    ap.add_argument("--headless", action="store_true")
    ap.add_argument("--timeout", type=int, default=1800)
    args = ap.parse_args()

    outdir = os.path.join(DATA, "raw_%s" % dt.date.today().isoformat())
    os.makedirs(outdir, exist_ok=True)
    os.makedirs(PROFILE, exist_ok=True)

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=args.headless,
            viewport={"width": 1500, "height": 950},
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(HOME, wait_until="domcontentloaded", timeout=60000)
        time.sleep(5)

        if not logged_in(ctx, page):
            print("👉 请在打开的 Edge 窗口里扫码登录微信公众号后台", flush=True)
            print("   （登录完成后什么都不用做，脚本会自己继续）", flush=True)
            if not wait_login(ctx, page, args.timeout):
                print("❌ 等待登录超时", flush=True)
                ctx.close()
                return 1
            time.sleep(4)

        tk = token_of(page)
        print("✅ 已登录   token=%s   url=%s" % (tk, page.url), flush=True)

        if args.login_only and not (args.dump_home or args.articles or args.analysis):
            ctx.close()
            return 0

        if args.dump_home or (not args.articles and not args.analysis):
            page.goto(HOME, wait_until="domcontentloaded", timeout=60000)
            time.sleep(5)
            dump(page, "wx_home", outdir)

        if tk:
            if args.articles or (not args.dump_home and not args.analysis):
                u = "https://mp.weixin.qq.com/cgi-bin/appmsg?begin=0&count=20&type=9&action=list_ex&token=%s&lang=zh_CN" % tk
                page.goto(u, wait_until="domcontentloaded", timeout=60000)
                time.sleep(6)
                dump(page, "wx_articles", outdir)
            if args.analysis or (not args.dump_home and not args.articles):
                for tag, u in [
                    ("wx_analysis_all", "https://mp.weixin.qq.com/misc/appmsganalysis?action=all&token=%s&lang=zh_CN" % tk),
                    ("wx_analysis_content", "https://mp.weixin.qq.com/misc/appmsganalysis?action=content&token=%s&lang=zh_CN" % tk),
                ]:
                    try:
                        page.goto(u, wait_until="domcontentloaded", timeout=60000)
                        time.sleep(7)
                        dump(page, tag, outdir)
                    except Exception as e:
                        print("   ⚠️ %s: %s" % (tag, e), flush=True)

        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
