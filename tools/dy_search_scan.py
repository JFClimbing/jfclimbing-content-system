#!/usr/bin/env python3
"""抖音搜索页样本抓取：标题 + 点赞 + 封面图（用于爆款封面拆解）"""
import json
import os
import re
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from playwright.sync_api import sync_playwright

ROOT = r"D:\骄峰运营"
UD = os.path.join(ROOT, ".auth-edge")
OUT = os.path.join(ROOT, "data", "douyin", "dy_search_2026-10-26.json")
IMGDIR = os.path.join(ROOT, "workspace", "refs_dy_cover")
os.makedirs(IMGDIR, exist_ok=True)
os.makedirs(os.path.dirname(OUT), exist_ok=True)

QUERIES = ["攀岩", "攀岩 新手", "攀岩 教学", "顶绳 攀岩", "攀岩 装备"]

CARD_JS = """
() => {
  const out = [];
  const cards = document.querySelectorAll('div[data-e2e="scroll-list"] div, ul li');
  for (const c of cards) {
    const txt = (c.innerText || '').trim();
    if (txt.length < 12 || txt.length > 400) continue;
    const img = c.querySelector('img');
    if (!img) continue;
    const a = c.querySelector('a[href*="/video/"]');
    out.push({txt: txt, img: img.src || img.getAttribute('data-src') || '',
              href: a ? a.href : ''});
  }
  return out.slice(0, 60);
}
"""


def collect(pg, query, n_scroll=4):
    url = "https://www.douyin.com/search/" + query.replace(" ", "%20")
    pg.goto(url, wait_until="domcontentloaded", timeout=60000)
    time.sleep(3)
    seen, rows = set(), []
    for _ in range(n_scroll):
        cards = pg.evaluate(CARD_JS)
        for c in cards:
            key = c["txt"][:40]
            if key in seen:
                continue
            seen.add(key)
            rows.append(c)
        pg.mouse.wheel(0, 1600)
        time.sleep(1.6)
    return rows


def main():
    allrows = []
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            UD, channel="msedge", headless=True,
            viewport={"width": 1680, "height": 1050})
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()
        for q in QUERIES:
            try:
                rows = collect(pg, q)
                print(f"== {q}: {len(rows)}")
                for r in rows:
                    r["query"] = q
                allrows += rows
            except Exception as e:
                print("ERR", q, e)
        ctx.close()

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(allrows, f, ensure_ascii=False, indent=1)
    print("saved", OUT, len(allrows))


if __name__ == "__main__":
    main()
