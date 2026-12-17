# -*- coding: utf-8 -*-
"""抖音创作者中心作品数据（接口版）

旧脚本 dy_review_windows.py 依赖 DOM 类名 div[class*="video-card-content"]，
抖音改版后卡片类名变成 creator-work-card__*，DOM 抓取会拿到 0 条。
这里改为拦截列表页自己的 JSON 接口：
    /janus/douyin/creator/pc/work_list?status=0&count=12&max_cursor=...
滚动触发翻页，把所有响应合并去重。

用法：
    python tools/dy_works_api.py            # 抓取并写 data/douyin/dy_works_YYYY-MM-DD.json
    python tools/dy_works_api.py --no-headless   # 有头，便于看登录态
"""
import argparse
import datetime as dt
import json
import os
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "douyin")
PROFILE = os.path.join(ROOT, ".auth-edge")
URL = "https://creator.douyin.com/creator-micro/content/manage"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def collect(headless=True, max_scroll=30):
    payloads = []

    def on_resp(resp):
        if "/janus/douyin/creator/pc/work_list" in resp.url:
            try:
                payloads.append(resp.json())
            except Exception:
                pass

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, executable_path=EDGE, headless=headless,
            viewport={"width": 1600, "height": 1000})
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()
        pg.on("response", on_resp)
        pg.goto(URL, wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)

        seen = 0
        for i in range(max_scroll):
            pg.mouse.move(800, 600)
            pg.mouse.wheel(0, 2600)
            pg.wait_for_timeout(1400)
            n = sum(len(b.get("aweme_list") or []) for b in payloads)
            if n == seen and i > 3:
                break
            seen = n
            if payloads and payloads[-1].get("has_more") is False:
                break

        total = payloads[0].get("total") if payloads else 0
        items, byid = [], {}
        for b in payloads:
            for it in (b.get("aweme_list") or []):
                aid = it.get("aweme_id")
                if aid in byid:
                    continue
                byid[aid] = True
                items.append(it)
        ctx.close()
    return items, total


def to_row(it):
    st = it.get("statistics") or {}
    ts = it.get("create_time") or 0
    day = dt.datetime.fromtimestamp(ts).strftime("%Y-%m-%d") if ts else ""
    raw = {
        "播放": st.get("play_count", 0),
        "点赞": st.get("digg_count", 0),
        "评论": st.get("comment_count", 0),
        "分享": st.get("share_count", 0),
        "收藏": st.get("collect_count", 0),
        "吸粉量": "-",          # 列表接口不返回，需 dy_fans.py 的账号总览
        "aweme_id": str(it.get("aweme_id") or ""),
        "体裁": "图文" if it.get("images") else "视频",
    }
    return {
        "title": (it.get("desc") or "").strip(),
        "raw": raw,
        "images": None,
        "date": day,
        "sched": "",
        "status": "published",
        "pinned": bool(it.get("is_pinned")),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-headless", action="store_true")
    args = ap.parse_args()

    items, total = collect(headless=not args.no_headless)
    if not items:
        print("❌ 0 条：登录态过期或接口变更", file=sys.stderr)
        return 1

    rows = [to_row(it) for it in items]
    rows.sort(key=lambda r: r["date"], reverse=True)
    today = dt.date.today().isoformat()
    os.makedirs(DATA, exist_ok=True)
    out = os.path.join(DATA, f"dy_works_{today}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)

    plays = [r["raw"]["播放"] for r in rows]
    plays.sort()
    print(f"✅ {len(rows)} 条 / 接口 total={total}")
    print(f"   总播放 {sum(r['raw']['播放'] for r in rows)} / 中位 {plays[len(plays)//2]}")
    print(f"   → {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
