#!/usr/bin/env python3
"""抖音作品封面点击率抓取（Playwright + 系统 Edge，复用 .auth-edge 登录态）

数据来自创作者中心 work_list 接口两个数组：
  aweme_list -> 标题/发布时间/类型/时长/统计
  items      -> 逐条 metrics（cover_click_rate / cover_show / bounce_rate_2s ...）
注：图文作品通常没有 cover_click_rate（写 None）。

用法:
  python tools/dy_cover_stats.py            # 抓取并保存 data/douyin/dy_cover_YYYY-MM-DD.json
  python tools/dy_cover_stats.py --table    # 只打印本地最新快照
依赖: playwright（已装），系统 Edge（channel=msedge）
"""
import json
import os
import sys
import time
import datetime

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UD = os.path.join(ROOT, ".auth-edge")
OUT_DIR = os.path.join(ROOT, "data", "douyin")
os.makedirs(OUT_DIR, exist_ok=True)

API = ("https://creator.douyin.com/janus/douyin/creator/pc/work_list"
       "?status=0&count=20&max_cursor={cursor}&scene=star_atlas"
       "&device_platform=android&aid=1128")

PCT = ("cover_click_rate", "bounce_rate_2s", "completion_rate_5s", "completion_rate",
       "avg_view_proportion", "fan_view_proportion", "like_rate", "favorite_rate",
       "share_rate", "subscribe_rate")


def num(v, key=""):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return round(x * 100, 2) if key in PCT else round(x, 2)


def fetch():
    rows, seen = [], set()
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            UD, channel="msedge", headless=True,
            viewport={"width": 1680, "height": 1050})
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://creator.douyin.com/creator-micro/content/manage",
                  wait_until="domcontentloaded", timeout=90000)
        time.sleep(3)

        cursor, page_no = 0, 0
        while page_no < 20:
            r = ctx.request.get(API.format(cursor=cursor), headers={
                "Referer": "https://creator.douyin.com/creator-micro/content/manage"})
            if not r.ok:
                print(f"  HTTP {r.status}")
                break
            js = r.json()
            metas = {str(a.get("aweme_id") or a.get("item_id")): a
                     for a in (js.get("aweme_list") or [])}
            items = js.get("items") or []
            if not items and not metas:
                break
            for it in items:
                aid = str(it.get("id"))
                if aid in seen:
                    continue
                seen.add(aid)
                a = metas.get(aid, {})
                m = it.get("metrics") or {}
                st = a.get("statistics") or {}
                video = a.get("video") or {}
                rows.append({
                    "id": aid,
                    "title": (a.get("desc") or it.get("description") or "")[:120],
                    "date": datetime.datetime.fromtimestamp(
                        int(it.get("create_time") or a.get("create_time") or 0)
                    ).strftime("%Y-%m-%d %H:%M"),
                    "kind": "视频" if it.get("video_info") else "图文",
                    "dur_s": round((video.get("duration") or 0) / 1000, 1),
                    "play": int(float(m.get("view_count") or st.get("play_count") or 0)),
                    "digg": int(float(m.get("like_count") or st.get("digg_count") or 0)),
                    "collect": int(float(m.get("favorite_count") or st.get("collect_count") or 0)),
                    "share": int(float(m.get("share_count") or st.get("share_count") or 0)),
                    "fans": int(float(m.get("subscribe_count") or 0)),
                    "cover_click": num(m.get("cover_click_rate"), "cover_click_rate"),
                    "cover_show": int(float(m.get("cover_show") or 0)),
                    "bounce2s": num(m.get("bounce_rate_2s"), "bounce_rate_2s"),
                    "finish5s": num(m.get("completion_rate_5s"), "completion_rate_5s"),
                    "avg_view": num(m.get("avg_view_second")),
                    "avg_prop": num(m.get("avg_view_proportion"), "avg_view_proportion"),
                })
            page_no += 1
            more = js.get("has_more")
            cursor = js.get("max_cursor") or 0
            print(f"  page {page_no}: items {len(items)} meta {len(metas)} total {len(rows)} more={more}")
            if not more:
                break
            time.sleep(0.8)
        ctx.close()
    return rows


def save(rows):
    today = datetime.date.today().isoformat()
    p = os.path.join(OUT_DIR, f"dy_cover_{today}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"fetched_at": datetime.datetime.now().isoformat(timespec="seconds"),
                   "items": rows}, f, ensure_ascii=False, indent=1)
    print(f"  💾 {p}")
    return p


def table(rows):
    vs = [r for r in rows if r["kind"] == "视频"]
    vs.sort(key=lambda r: (r.get("cover_click") is None, -(r.get("cover_click") or 0)))
    print(f"\n【视频作品 · 按封面点击率排序】\n"
          f"{'封面点击':>8}{'曝光':>7}{'播放':>8}{'2秒跳出':>8}{'5秒完播':>8}{'均看':>7}  {'日期':<16} 标题")
    for r in vs:
        cc = f"{r['cover_click']:.2f}%" if r.get("cover_click") is not None else "—"
        b2 = f"{r['bounce2s']:.1f}%" if r.get("bounce2s") is not None else "—"
        f5 = f"{r['finish5s']:.1f}%" if r.get("finish5s") is not None else "—"
        print(f"{cc:>8}{r['cover_show']:>7}{r['play']:>8}{b2:>8}{f5:>8}{str(r['avg_view']):>7}  {r['date']:<16} {r['title'][:30]}")
    ok = [r["cover_click"] for r in vs if r.get("cover_click") is not None]
    if ok:
        ok.sort()
        print(f"\n有封面数据 {len(ok)} 条 / 视频 {len(vs)} 条：中位 {ok[len(ok)//2]:.2f}%  最高 {max(ok):.2f}%  最低 {min(ok):.2f}%")
    imgs = [r for r in rows if r["kind"] == "图文"]
    if imgs:
        imgs.sort(key=lambda r: -r["play"])
        print("\n【图文作品 · 播放前 5】")
        for r in imgs[:5]:
            print(f"  播{r['play']:>6}  藏{r['collect']:>4}  {r['date']:<16} {r['title'][:36]}")


def latest():
    import glob
    fs = sorted(glob.glob(os.path.join(OUT_DIR, "dy_cover_*.json")))
    return json.load(open(fs[-1], encoding="utf-8"))["items"] if fs else None


def main():
    if "--table" in sys.argv:
        rows = latest()
        if not rows:
            print("还没有快照，先跑一次抓取")
            return
        table(rows)
        return
    print("📡 抓取封面点击率…")
    rows = fetch()
    print(f"   ✅ {len(rows)} 条")
    save(rows)
    table(rows)


if __name__ == "__main__":
    main()
