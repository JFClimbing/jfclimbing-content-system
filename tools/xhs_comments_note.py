#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""抓小红书「快挂建站」笔记的评论（创作者中心登录态 + 带 xsec_token 打开笔记页）。

用法：python tools/xhs_comments_note.py
产出：workspace/xhs_comments_kua.json
"""
import json
import pathlib
import time
import urllib.parse

ROOT = pathlib.Path(r"D:\骄峰运营")
NOTE_ID = "6adf4bd20000000018009322"
TOKEN = "YBo4um9K2AN5yJELK3h0H4KkRelbcsSDPAKmpmbH7eydI="


def main():
    from playwright.sync_api import sync_playwright

    hits, comments = [], []
    url = ("https://www.xiaohongshu.com/explore/" + NOTE_ID
           + "?xsec_token=" + urllib.parse.quote(TOKEN, safe="") + "&xsec_source=pc_creatormng")

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(ROOT / ".auth-edge"), channel="msedge", headless=True,
            viewport={"width": 1440, "height": 1000})
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()

        def on_resp(r):
            u = r.url
            if "comment" not in u:
                return
            ct = r.headers.get("content-type") or ""
            if "json" not in ct:
                return
            try:
                d = r.json()
            except Exception:
                return
            hits.append({"url": u[:160], "data": d})

        pg.on("response", on_resp)
        pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)

        for _ in range(5):
            pg.mouse.wheel(0, 1200)
            time.sleep(0.8)

        # DOM 兜底：评论节点
        try:
            texts = pg.eval_on_selector_all(
                ".comment-item .content, .comment-item .note-text, .comment-inner .content",
                "els => els.map(e => e.innerText.trim()).filter(Boolean)")
        except Exception:
            texts = []

        (ROOT / "workspace" / "xhs_comments_capture2.json").write_text(
            json.dumps(hits, ensure_ascii=False)[:2000000], encoding="utf-8")
        print("api hits:", len(hits), "dom texts:", len(texts))
        for t in texts[:20]:
            print(" ·", t.replace("\n", " ")[:80])
        if hits:
            for h in hits:
                print("URL:", h["url"].split("?")[0][-50:])
        ctx.close()


if __name__ == "__main__":
    main()
