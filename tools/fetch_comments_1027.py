#!/usr/bin/env python
"""抓「快挂建站」一期在抖音/小红书的评论（创作者中心已登录态，直接调接口）。

产出：workspace/comments_1027.json   {douyin:[...], xhs:[...]}
"""
import json
import pathlib
import time
import urllib.parse

ROOT = pathlib.Path(r"D:\骄峰运营")
OUT = ROOT / "workspace"
JS = ("async (u) => { const r = await fetch(u, {credentials:'include'});"
      " return {s:r.status, t:(await r.text()).slice(0,400000)}; }")

DY_ITEM_ENC = ("@jfdo5bFFREf7tche7r7judV5pS6Qbyz3KaklNqRhgK5IswGZR4wnWI00IRZ29Op5Ao9wi8K1yD7ijtJ7i2o8uQ==")
DY_ITEM_PLAIN = "7700950648908879177"


def get_douyin(pg):
    q = urllib.parse.quote(DY_ITEM_ENC, safe="")
    out, cursor = [], 0
    for _ in range(6):
        u = (f"https://creator.douyin.com/aweme/v1/creator/comment/list/?"
             f"item_id={q}&cursor={cursor}&count=30&aid=2906&app_name=aweme_creator_platform")
        r = pg.evaluate(JS, [u])
        if r["s"] != 200:
            print("dy status", r["s"]); break
        j = json.loads(r["t"])
        lst = j.get("comment_info_list") or []
        for c in lst:
            ui = c.get("user_info") or {}
            out.append({
                "platform": "douyin",
                "user": ui.get("screen_name") or "",
                "text": c.get("text") or "",
                "likes": int(c.get("digg_count") or 0),
                "time": time.strftime("%Y-%m-%d %H:%M", time.localtime(int(c.get("create_time") or 0))),
                "is_author": bool(c.get("is_author")),
                "replies": int(c.get("reply_count") or 0),
            })
        print("dy page cursor", cursor, "got", len(lst), "more", j.get("has_more"))
        if not j.get("has_more"):
            break
        cursor = j.get("cursor") or (cursor + 30)
    return out


def get_xhs(pg):
    """先拿笔记列表找 note_id，再拉评论。"""
    notes = None
    for u in [
        "https://creator.xiaohongshu.com/api/sns/web/v1/user/notes?num=30&cursor=",
        "https://creator.xiaohongshu.com/web_api/sns/v2/note/manager/list?page=1&page_size=30",
    ]:
        r = pg.evaluate(JS, [u])
        print("xhs notes api", u.split("?")[0][-30:], r["s"], len(r["t"]))
        if r["s"] == 200 and len(r["t"]) > 200:
            notes = (notes or []) + [{"url": u, "body": r["t"][:300000]}]
    note_id, token = None, None
    if notes:
        for n in notes:
            s = n["body"]
            i = 0
            while True:
                i = s.find("快挂建站", i)
                if i < 0:
                    break
                seg = s[max(0, i - 800): i + 200]
                for key in ("note_id", "id"):
                    k = seg.rfind(f'"{key}"')
                    if k >= 0:
                        v = seg[k + len(key) + 3: k + len(key) + 60].split('"')[0]
                        if v and len(v) > 10:
                            note_id = note_id or v
                for key in ("xsec_token", "xsec_source"):
                    k = seg.rfind(f'"{key}"')
                    if k >= 0 and token is None:
                        token = seg[k + len(key) + 3: k + len(key) + 80].split('"')[0]
                i += 1
    print("xhs note_id:", note_id, "token:", (token or "")[:20])

    out = []
    if note_id:
        for cu in [
            f"https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id={note_id}&cursor=&top_comment_id=&image_formats=jpg,webp,avif",
            f"https://edith.xiaohongshu.com/api/sns/web/v1/comment/page?note_id={note_id}&cursor=",
            f"https://creator.xiaohongshu.com/api/sns/web/v1/comment/list?note_id={note_id}&cursor=&page=1&page_size=20",
        ]:
            r = pg.evaluate(JS, [cu])
            if r["s"] != 200:
                print("xhs comment api", cu.split("?")[0][-30:], r["s"]); continue
            try:
                j = json.loads(r["t"])
            except Exception:
                continue
            lst = (j.get("data") or {}).get("comments") or j.get("comments") or []
            print("xhs comment api", cu.split("?")[0][-30:], "got", len(lst))
            for c in lst:
                ui = c.get("user_info") or c.get("user") or {}
                out.append({
                    "platform": "xhs",
                    "user": ui.get("nickname") or ui.get("nick_name") or "",
                    "text": c.get("content") or "",
                    "likes": int(c.get("like_count") or 0),
                    "time": str(c.get("create_time") or ""),
                    "is_author": False,
                    "replies": int(c.get("sub_comment_count") or 0),
                })
            if out:
                break
    return out


def main():
    from playwright.sync_api import sync_playwright
    res = {}
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(ROOT / ".auth-edge"), channel="msedge", headless=True,
            viewport={"width": 1440, "height": 1000})
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()
        pg.goto("https://creator.douyin.com/creator-micro/content/manage",
                wait_until="domcontentloaded", timeout=60000)
        time.sleep(2)
        res["douyin"] = get_douyin(pg)
        ctx.close()

        ctx = p.chromium.launch_persistent_context(
            str(ROOT / ".auth-xhs"), channel="msedge", headless=True,
            viewport={"width": 1440, "height": 1000})
        pg = ctx.pages[0] if ctx.pages else ctx.new_page()
        pg.goto("https://creator.xiaohongshu.com/new/note-manager",
                wait_until="domcontentloaded", timeout=60000)
        time.sleep(3)
        res["xhs"] = get_xhs(pg)
        ctx.close()

    dst = OUT / "comments_1027.json"
    dst.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("douyin:", len(res["douyin"]), "xhs:", len(res["xhs"]), "->", dst)
    for plat in ("douyin", "xhs"):
        print(f"\n== {plat} ==")
        for c in res[plat]:
            print(f" · [{c['user']}] {c['text'][:70]}  (赞{c['likes']})")


if __name__ == "__main__":
    main()
