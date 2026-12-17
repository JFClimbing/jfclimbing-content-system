#!/usr/bin/env python
"""抓抖音 / 小红书 创作者中心「评论管理」里的评论（Playwright + 系统 Edge）。

用法：
    python tools/fetch_comments.py dy     # 抖音
    python tools/fetch_comments.py xhs    # 小红书
输出：
    workspace/comments_<platform>.json     归一化列表
    workspace/comments_raw_<platform>/*.json  原始响应（排错用）
"""
import json
import os
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "workspace"
OUT.mkdir(exist_ok=True)

DY_PROFILE = str(ROOT / ".auth-edge")
XHS_PROFILE = str(ROOT / ".auth-xhs")

DY_URL = "https://creator.douyin.com/creator-micro/interaction/comment"
XHS_URLS = [
    "https://creator.xiaohongshu.com/new/comment",
    "https://creator.xiaohongshu.com/creator/comment",
]

KEYS = ("comment", "message", "interact")


def norm_dy(obj):
    """从抖音响应里挖评论。"""
    out = []
    stack = [obj]
    while stack:
        cur = stack.pop()
        if isinstance(cur, dict):
            # 常见字段组合
            text = cur.get("text") or cur.get("content") or cur.get("comment_text")
            user = cur.get("user_name") or cur.get("nickname") or cur.get("user_nickname")
            title = (cur.get("item_title") or cur.get("aweme_title") or
                     cur.get("video_title") or cur.get("title"))
            if text and user:
                out.append({
                    "platform": "douyin",
                    "user": str(user)[:40],
                    "text": str(text)[:400],
                    "item_title": str(title or "")[:120],
                    "time": str(cur.get("create_time") or cur.get("time") or ""),
                    "likes": cur.get("digg_count") or cur.get("like_count") or 0,
                })
            for v in cur.values():
                if isinstance(v, (dict, list)):
                    stack.append(v)
        elif isinstance(cur, list):
            stack.extend(cur)
    return out


def norm_xhs(obj):
    out = []
    stack = [obj]
    while stack:
        cur = stack.pop()
        if isinstance(cur, dict):
            text = cur.get("content") or cur.get("text")
            user = cur.get("nickname") or cur.get("user_name")
            if isinstance(cur.get("user"), dict):
                user = user or cur["user"].get("nickname")
            title = (cur.get("note_title") or cur.get("title") or
                     cur.get("noteTitle"))
            if text and user:
                out.append({
                    "platform": "xhs",
                    "user": str(user)[:40],
                    "text": str(text)[:400],
                    "item_title": str(title or "")[:120],
                    "time": str(cur.get("create_time") or cur.get("time") or ""),
                    "likes": cur.get("like_count") or 0,
                })
            for v in cur.values():
                if isinstance(v, (dict, list)):
                    stack.append(v)
        elif isinstance(cur, list):
            stack.extend(cur)
    return out


def run(platform):
    from playwright.sync_api import sync_playwright

    profile = DY_PROFILE if platform == "dy" else XHS_PROFILE
    raws = []
    found = []

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            profile,
            channel="msedge",
            headless=True,
            viewport={"width": 1440, "height": 1000},
            args=["--disable-blink-features=AutomationControlled"],
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()

        def on_resp(resp):
            u = resp.url
            if not any(k in u for k in KEYS):
                return
            if "application/json" not in (resp.headers.get("content-type") or ""):
                return
            try:
                data = resp.json()
            except Exception:
                return
            raws.append({"url": u, "data": data})
            found.extend(norm_dy(data) if platform == "dy" else norm_xhs(data))

        page.on("response", on_resp)

        urls = [DY_URL] if platform == "dy" else XHS_URLS
        opened = False
        for u in urls:
            try:
                page.goto(u, wait_until="domcontentloaded", timeout=45000)
            except Exception as e:
                print("goto fail", u, e)
                continue
            time.sleep(4)
            if "login" in page.url:
                print("!! 需要登录（登录态过期）：", page.url)
                continue
            opened = True
            break
        if not opened:
            ctx.close()
            print("FAIL: 打开评论管理页失败")
            return 1

        print("page:", page.url)
        # 滚动加载
        for i in range(12):
            page.mouse.wheel(0, 1400)
            time.sleep(0.8)
        # 有的页面是"按作品分组"，再点开列表标签
        for sel in ["text=全部评论", "text=作品评论", "text=评论"]:
            try:
                el = page.query_selector(sel)
                if el:
                    el.click()
                    time.sleep(1.5)
            except Exception:
                pass
        page.mouse.wheel(0, 12000)
        time.sleep(2)
        ctx.close()

    # 去重
    seen = set()
    uniq = []
    for c in found:
        k = (c["platform"], c["user"], c["text"])
        if k in seen:
            continue
        seen.add(k)
        uniq.append(c)

    rawdir = OUT / f"comments_raw_{platform}"
    rawdir.mkdir(exist_ok=True)
    for i, r in enumerate(raws[:40]):
        (rawdir / f"{i:02d}.json").write_text(
            json.dumps(r, ensure_ascii=False)[:200000], encoding="utf-8")

    dst = OUT / f"comments_{platform}.json"
    dst.write_text(json.dumps({"count": len(uniq), "comments": uniq},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    print("raw responses:", len(raws), "comments:", len(uniq), "->", dst)
    for c in uniq[:15]:
        print(" ·", c["user"], "|", c["text"][:60])
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1] if len(sys.argv) > 1 else "dy"))
