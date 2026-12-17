# -*- coding: utf-8 -*-
"""
capcut_check.py —— 诊断剪映网页版的登录态 + 草稿可见性（只读）

跑三件事：
  1) 打开 capcut.cn 首页，判断是否已登录（找头像/登录按钮、看 cookie 名）
  2) 打开给定脚本 URL，dump 页面文字
  3) 打开脚本编辑器列表页，dump 页面文字 + 链接
输出 JSON + 三张截图。
"""
import json
import os
import sys
import io
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

SCRIPT_URL = ("https://www.capcut.cn/script-editor/"
              "HNK5NJ6V-5DZT-PGE8-DH9D-M6RYGGYNMHK?permission=0&groupId=0&openFrom=pc")
PROFILE = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\.auth-capcut"
OUT = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\data\capcut_check.json"
TMP = os.environ.get("TEMP", ".")

STATE_JS = r"""
() => {
  const txt = (document.body && document.body.innerText || '').slice(0, 2500);
  const cks = document.cookie.split(';').map(s => s.trim().split('=')[0]).filter(Boolean);
  const imgs = [...document.querySelectorAll('img')].slice(0, 12)
      .map(i => ({alt: i.alt, src: (i.src || '').slice(0, 120)}));
  const links = [...document.querySelectorAll('a')].slice(0, 40)
      .map(a => ({t: (a.innerText || '').trim().slice(0, 40), h: (a.href || '').slice(0, 160)}));
  const btns = [...document.querySelectorAll('button,[role=button]')].slice(0, 40)
      .map(b => (b.innerText || '').trim().slice(0, 40)).filter(Boolean);
  return {url: location.href, title: document.title, text: txt,
          cookieNames: cks, imgCount: imgs.length, imgs, links, buttons: btns};
}
"""


def grab(page, url, name, wait=6):
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
    except Exception as e:
        print("[check] goto fail %s: %s" % (url, e))
    time.sleep(wait)
    try:
        d = page.evaluate(STATE_JS)
    except Exception as e:
        d = {"error": str(e), "url": page.url}
    png = os.path.join(TMP, "capcut_%s.png" % name)
    try:
        page.screenshot(path=png)
        d["screenshot"] = png
    except Exception as e:
        d["screenshot_error"] = str(e)
    print("[check] ==== %s ====" % name)
    print("[check] url:", d.get("url"))
    print("[check] title:", d.get("title"))
    print("[check] cookies:", ",".join(d.get("cookieNames", []) or []))
    print("[check] buttons:", " | ".join(d.get("buttons", []) or []))
    print("[check] text:", (d.get("text") or "").replace("\n", " / ")[:700])
    print()
    return d


def main():
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    result = {}
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=False,
            viewport={"width": 1440, "height": 900})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        result["home"] = grab(page, "https://www.capcut.cn/", "home", wait=8)
        result["script_url"] = grab(page, SCRIPT_URL, "script", wait=8)
        result["editor_home"] = grab(page, "https://www.capcut.cn/script-editor", "editorhome", wait=8)
        with open(OUT, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=1)
        print("[check] dumped ->", OUT)
        ctx.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
