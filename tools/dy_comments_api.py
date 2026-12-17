#!/usr/bin/env python
"""用创作者中心已登录状态，直接调接口拿「快挂建站」那期的评论（抖音）。"""
import json
import pathlib
import time

ROOT = pathlib.Path(r"D:\骄峰运营")
PROFILE = str(ROOT / ".auth-edge")
OUT = ROOT / "workspace"
OUT.mkdir(exist_ok=True)

JS = r"""
async (args) => {
  const [url] = args;
  const r = await fetch(url, {credentials: "include"});
  const t = await r.text();
  return {status: r.status, body: t.slice(0, 200000)};
}
"""


def main():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE, channel="msedge", headless=True,
            viewport={"width": 1440, "height": 1000},
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto("https://creator.douyin.com/creator-micro/content/manage",
                  wait_until="domcontentloaded", timeout=60000)
        time.sleep(3)

        # 1) 作品列表
        wl_urls = [
            "https://creator.douyin.com/janus/douyin/creator/pc/work_list?page=1&page_size=50&status=0&type=0",
            "https://creator.douyin.com/aweme/v1/creator/item/list/?count=20&cursor=0",
        ]
        works = None
        for u in wl_urls:
            r = page.evaluate(JS, [u])
            print("work_list", u[:70], "->", r["status"], len(r["body"]))
            if r["status"] == 200 and '"' in r["body"]:
                try:
                    works = json.loads(r["body"])
                    break
                except Exception:
                    pass
        if not works:
            print("FAIL work_list")
            ctx.close()
            return
        (OUT / "dy_worklist_raw.json").write_text(
            json.dumps(works, ensure_ascii=False)[:500000], encoding="utf-8")

        # 2) 找快挂建站
        target = None
        stack = [works]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                title = (cur.get("title") or cur.get("desc") or cur.get("item_title") or "")
                iid = cur.get("item_id") or cur.get("aweme_id") or cur.get("id")
                if iid and title and ("快挂" in title or "建站" in title):
                    if "快挂" in title and "建站" in title:
                        target = (iid, title)
                        break
                    target = target or (iid, title)
                for v in cur.values():
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(cur, list):
                stack.extend(cur)
        print("target:", target)
        if not target:
            ctx.close()
            return
        iid = target[0]

        # 3) 评论接口（多候选）
        cands = [
            f"https://creator.douyin.com/aweme/v1/creator/comment/list/?item_id={iid}&cursor=0&count=20&aid=2906&app_name=aweme_creator_platform",
            f"https://creator.douyin.com/janus/douyin/creator/pc/comment/list?item_id={iid}&cursor=0&count=20",
            f"https://creator.douyin.com/aweme/v1/creator/comment/list/?group_id={iid}&cursor=0&count=20",
        ]
        got = []
        for u in cands:
            r = page.evaluate(JS, [u])
            body = r["body"]
            print("comment api", u.split("?")[0][-40:], "->", r["status"], len(body))
            if r["status"] == 200 and len(body) > 60:
                try:
                    j = json.loads(body)
                except Exception:
                    continue
                if j.get("comments") or j.get("comment_list"):
                    got.append({"url": u, "data": j})
        (OUT / "dy_comments_raw.json").write_text(
            json.dumps(got, ensure_ascii=False)[:800000], encoding="utf-8")
        ctx.close()
        print("saved raw groups:", len(got))


if __name__ == "__main__":
    main()
