# -*- coding: utf-8 -*-
"""
capcut_probe.py —— 剪映网页版「脚本编辑器」DOM 探针（只读，不改数据）

用途：登录后把脚本编辑器表格的真实 DOM 结构 dump 成 JSON + 截图，
      供下一步写「自动灌表」脚本用。本脚本不点击任何会改数据的按钮。

用法：
  python capcut_probe.py [--url <脚本编辑器URL>] [--timeout 480]

本机固定事实（见 ~/.dsh/AGENTS.md）：PATH 里没有 python/playwright；
浏览器只能用系统 Edge，不能 playwright install chromium。
"""
import argparse
import json
import os
import sys
import time
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

DEFAULT_URL = "https://www.capcut.cn/script-editor/CDC8B6AB-F1JV-XQWS-P9V2-9CUOVV0OK4JA"
PROFILE_DIR = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\.auth-capcut"
OUT_JSON = r"C:\Users\JF\Desktop\运营\jfclimbing-content-system\data\capcut_dom.json"
OUT_PNG = os.path.join(os.environ.get("TEMP", "."), "capcut_dom.png")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

DUMP_JS = r"""
() => {
  const info = (el) => {
    if (!el || !el.tagName) return null;
    const cls = (el.className && typeof el.className === 'string') ? el.className : '';
    return el.tagName.toLowerCase() + (cls ? '.' + cls.trim().split(/\s+/).join('.') : '');
  };
  const path = (el) => {
    const parts = [];
    let cur = el;
    for (let i = 0; i < 6 && cur && cur.tagName; i++) {
      let seg = cur.tagName.toLowerCase();
      if (cur.id) seg += '#' + cur.id;
      const c = (cur.className && typeof cur.className === 'string') ? cur.className.trim().split(/\s+/).filter(Boolean) : [];
      if (c.length) seg += '.' + c.slice(0, 3).join('.');
      parts.unshift(seg);
      cur = cur.parentElement;
    }
    return parts.join(' > ');
  };
  const rect = (el) => { const r = el.getBoundingClientRect();
    return {x: Math.round(r.x), y: Math.round(r.y), w: Math.round(r.width), h: Math.round(r.height)}; };

  const editables = [...document.querySelectorAll('[contenteditable]')].map((el, i) => {
    const anc = [];
    let cur = el.parentElement;
    for (let k = 0; k < 7 && cur && cur.tagName; k++) { anc.push(info(cur)); cur = cur.parentElement; }
    return { i, tag: el.tagName.toLowerCase(), cls: info(el), ce: el.getAttribute('contenteditable'),
             text: (el.innerText || '').slice(0, 200), rect: rect(el), ancestors: anc, path: path(el) };
  });

  const pick = (sel) => [...document.querySelectorAll(sel)].slice(0, 40).map(el => ({
      cls: info(el), text: (el.innerText || '').slice(0, 120), rect: rect(el), path: path(el) }));

  const buttons = pick('button, [role=button], .lv_btn, [class*=btn]');

  return {
    url: location.href,
    title: document.title,
    bodyText: (document.body.innerText || '').slice(0, 3000),
    counts: {
      contenteditable: editables.length,
      tables: document.querySelectorAll('table').length,
      etable: document.querySelectorAll('[class*=etable]').length,
      lv_etable_input: document.querySelectorAll('.lv_etable-input').length,
      lv_etable_placeholder: document.querySelectorAll('.lv_etable-placeholder').length,
      buttons: document.querySelectorAll('button').length,
    },
    editables,
    buttons,
    etableNodes: pick('[class*=etable]'),
  };
}
"""

LOGIN_HINT = ("登录", "扫码", "登录账号")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=DEFAULT_URL)
    ap.add_argument("--timeout", type=int, default=480, help="等登录的最长秒数")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    os.makedirs(PROFILE_DIR, exist_ok=True)

    with sync_playwright() as p:
        # channel="msedge" 会自动用系统 Edge（不能同时传 executable_path）
        ctx = p.chromium.launch_persistent_context(
            PROFILE_DIR, channel="msedge", headless=False,
            viewport={"width": 1440, "height": 900},
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(args.url, wait_until="domcontentloaded", timeout=60000)
        print("[probe] opened:", page.url)

        # 关掉新手引导浮层（有「跳过」就点）
        for _ in range(3):
            try:
                el = page.query_selector("text=跳过")
                if el and el.is_visible():
                    el.click()
                    print("[probe] dismissed onboarding (跳过)")
                    time.sleep(1)
                else:
                    break
            except Exception:
                break

        deadline = time.time() + args.timeout
        logged = False
        while time.time() < deadline:
            try:
                n = page.evaluate("() => document.querySelectorAll('[contenteditable]').length")
            except Exception:
                n = 0
            if n > 0:
                logged = True
                break
            try:
                body = page.inner_text("body")[:400]
            except Exception:
                body = ""
            print("[probe] waiting... editable=%d | %s" % (n, body.replace("\n", " ")[:120]))
            time.sleep(5)

        if not logged:
            print("[probe] TIMEOUT: 没等到表格出现（可能一直没登录）。当前 URL:", page.url)
            try:
                page.screenshot(path=OUT_PNG, full_page=False)
                print("[probe] screenshot:", OUT_PNG)
            except Exception as e:
                print("[probe] screenshot failed:", e)
            ctx.close()
            return 2

        time.sleep(3)
        data = page.evaluate(DUMP_JS)
        with open(OUT_JSON, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        print("[probe] logged in. dumped ->", OUT_JSON)
        print("[probe] counts:", json.dumps(data["counts"], ensure_ascii=False))
        print("[probe] editable cells:", len(data["editables"]))
        try:
            page.screenshot(path=OUT_PNG, full_page=False)
            print("[probe] screenshot:", OUT_PNG)
        except Exception as e:
            print("[probe] screenshot failed:", e)
        ctx.close()
        return 0


if __name__ == "__main__":
    sys.exit(main())
