#!/usr/bin/env python3
"""抖音作品数据 · Windows 一键抓取（Playwright + 系统 Edge）

用法:
  python tools/dy_review_windows.py               # 抓取 + 存快照 + 表格 + 增量 + 对答案
  python tools/dy_review_windows.py --login-only  # 只打开浏览器让你登录，不抓取
  python tools/dy_review_windows.py --diff        # 只看与上次快照的播放增量
  python tools/dy_review_windows.py --table       # 打印全量表格

依赖:
  pip install playwright
  使用系统 Edge（channel="msedge"），无需 playwright install 下载 Chromium。

首次运行会打开 Edge，你需要扫码/验证码登录抖音创作者中心一次；
登录态持久化到 .auth-edge/（已 gitignore），之后可复用，过期需重登。
"""
import json
import os
import re
import sys
import glob
import time
import datetime

# Windows 默认控制台编码 GBK 遇到 emoji 会抛 UnicodeEncodeError，统一转 UTF-8 输出
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError, OSError):
        pass

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("❌ 缺少 playwright。请先运行：pip install playwright")
    sys.exit(1)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)                      # 仓库根
DATA = os.path.join(ROOT, "data")                 # 仓库数据目录（仓库里唯一真实存在）
DOUYIN = os.path.join(DATA, "douyin")             # dy_works_*.json 抓取快照
REG = os.path.join(DATA, "prediction_registry.json")
USER_DATA = os.path.join(ROOT, ".auth-edge")      # 登录态持久化目录（gitignore）
URL = "https://creator.douyin.com/creator-micro/content/manage"
os.makedirs(DOUYIN, exist_ok=True)
os.makedirs(USER_DATA, exist_ok=True)

METRIC_ORDER = ["播放", "点赞", "评论", "分享", "收藏", "划走率",
                "文案展开率", "平均浏览图片数", "吸粉量"]

# 滚动加载列表：Douyin 作品列表是懒加载的自定义滚动容器，必须滚它才出卡片
SCROLL_JS = """
() => {
  const list = document.querySelector('div[class*="list-scroll"]')
             || document.querySelector('div[class*="scroll"]');
  if (list) {
    list.scrollTop += 800;
    return list.scrollTop;
  }
  window.scrollBy(0, 800);
  return -1;
}
"""

# 抓取：从卡片提取标题 + 指标标签/值（选择器沿用 ops-manual/数据复盘自动化.md 的结论）
EXTRACT_JS = """
() => {
  const out = [];
  const cards = document.querySelectorAll('div[class*="video-card-content"]');
  for (const c of cards) {
    const titleEl = c.querySelector('[class*="title"]');
    const metrics = {};
    const items = c.querySelectorAll('div[class*="metric-item-container"]');
    for (const it of items) {
      const lab = it.querySelector('div[class*="metric-label"]');
      const val = it.querySelector('div[class*="metric-value"], div[class*="value"]');
      if (lab && val) metrics[lab.innerText.trim()] = val.innerText.trim();
    }
    const head = c.innerText.split('\\n').map(s => s.trim()).filter(Boolean).slice(0, 12);
    // 标题元素里混入了「编辑作品/设置权限/删除作品」等悬停菜单文字，只取第一行
    const titleText = (titleEl ? titleEl.innerText : c.innerText).split('\\n')[0].trim();
    out.push({ title: titleText, head: head, metrics: metrics });
  }
  return { count: cards.length, cards: out };
}
"""


def num(v):
    """把后台原文归一化为数字：'3.3万'→33000，'1.2w'→12000，'55.32%'→55.32。

    旧实现是 str.replace("万", "0000")，'3.3万' 会变成 '3.30000' → 3.3，
    整整小 10000 倍，偏差%、区间判定、汇总中位数全部失真。
    """
    if v is None:
        return None
    s = str(v).strip().replace("%", "").replace(",", "")
    mul = 1.0
    for suffix, factor in (("万", 10000.0), ("w", 10000.0), ("W", 10000.0),
                           ("k", 1000.0), ("K", 1000.0)):
        if s.endswith(suffix):
            s = s[: -len(suffix)]
            mul = factor
            break
    try:
        return float(s.strip()) * mul
    except Exception:
        return None


# 登录后才会有这些会话 cookie。注意不要用 passport_csrf_token —— 未登录也会下发。
SESSION_COOKIES = ("sessionid", "sessionid_ss", "sid_tt", "sid_guard", "uid_tt")


def _logged_in(page, ctx):
    """登录判定：优先看会话 cookie（比 DOM 选择器稳），DOM 只作兜底。

    原来的实现只看 div[class*="list-scroll"] 之类的元素，抖音改版后
    元素没了就会误判成"没登录"，白白等到超时。
    """
    try:
        for c in ctx.cookies():
            if c.get("name") in SESSION_COOKIES and c.get("value"):
                return True
    except Exception:
        pass
    try:
        return bool(page.query_selector('div[class*="video-card-content"]')
                    or page.query_selector('div[class*="list-scroll"]'))
    except Exception:
        return False


def _wait_login(page, ctx, timeout=360):
    """等待登录完成（浏览器可见，用户扫码/验证码）。"""
    print("⏳ 请在弹出的 Edge 里完成抖音创作者中心登录（扫码 / 验证码）…")
    deadline = time.time() + timeout
    while time.time() < deadline:
        if _logged_in(page, ctx):
            print("✅ 已登录")
            return True
        time.sleep(2)
    return False


def scrape(page, rounds=80):
    """真实滚轮滚动 + 抓取，直到卡片数量连续多轮稳定。

    注意：此列表是自定义滚动容器，window.scrollBy / scrollTop 均无效，
    必须用真实滚轮事件（等价于 minis-browser-use 的 scroll 命令）。

    旧实现 standby 阈值只有 3 轮、间隔 0.8 秒 —— 懒加载还没回来就判定"稳定"，
    会提前收手（曾只抓到 12/26 条）。现在改成：JS 把内部容器拉到底 + 真实滚轮，
    间隔 1.5 秒，连续 6 轮不变才算稳定。
    """
    last = -1
    stable = 0
    for i in range(rounds):
        try:
            page.evaluate(
                """() => {
                    const l = document.querySelector('div[class*="list-scroll"]')
                           || document.querySelector('div[class*="scroll"]');
                    if (l) l.scrollTop = l.scrollHeight;
                    window.scrollTo(0, document.body.scrollHeight);
                }"""
            )
        except Exception:
            pass
        vw = page.viewport_size or {"width": 1280, "height": 720}
        page.mouse.move(vw["width"] // 2, vw["height"] // 2)
        page.mouse.wheel(0, 1400)
        time.sleep(1.5)
        r = page.evaluate(EXTRACT_JS)
        n = r.get("count", 0)
        if i % 5 == 0:
            print(f"   滚动 {i:>2}：{n} 张卡片")
        if n == last:
            stable += 1
            if stable >= 6 and n > 0:
                break
        else:
            stable = 0
        last = n
    return page.evaluate(EXTRACT_JS)


def parse(cards):
    out = []
    for c in cards:
        title = (c.get("title") or "").split("\n")[0].strip()
        m = {k: c.get("metrics", {}).get(k, "-") for k in METRIC_ORDER}
        out.append({"title": title[:120], "raw": m, "images": None,
                    "date": "", "sched": "", "status": "published", "pinned": False})
    return out


def save(posts):
    today = datetime.date.today().isoformat()
    p = os.path.join(DOUYIN, f"dy_works_{today}.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=1)
    print(f"   💾 已存 {p}")
    return p


def last_snapshot(exclude=None):
    fs = sorted(glob.glob(os.path.join(DOUYIN, "dy_works_*.json")))
    fs = [f for f in fs if f != exclude]
    if not fs:
        return None
    with open(fs[-1], encoding="utf-8") as f:
        return json.load(f)


def print_table(posts):
    print(f"\n{'标题':<24}{'播放':>8}{'赞':>6}{'评':>5}{'享':>5}{'藏':>5}{'划走':>8}{'展开':>8}{'浏览':>6}{'吸粉':>6}")
    for p in posts:
        r = p["raw"]
        print(f"{p['title'][:24]:<24}{r['播放']:>8}{r['点赞']:>6}{r['评论']:>5}"
              f"{r['分享']:>5}{r['收藏']:>5}{r['划走率']:>8}{r['文案展开率']:>8}"
              f"{r['平均浏览图片数']:>6}{r['吸粉量']:>6}")


def key(p):
    return (p["title"] or "")[:16]


def print_diff(old, new):
    om = {key(p): p for p in old}
    print("\n" + "=" * 72)
    print("📈 与上次快照的差异（播放增量）")
    print("=" * 72)
    for p in new:
        k = key(p)
        if k in om:
            a, b = num(om[k]["raw"]["播放"]), num(p["raw"]["播放"])
            if a is not None and b is not None and b != a:
                print(f"  {p['title'][:26]:<28} {a:>7.0f} → {b:>7.0f}  ({b - a:+.0f})")
        else:
            print(f"  🆕 {p['title'][:30]}  播放 {p['raw']['播放']}")


def auto_check(posts, force=False):
    if not os.path.exists(REG):
        print(f"⚠️ 找不到预测登记表，跳过自动对答案：{REG}")
        return
    with open(REG, encoding="utf-8") as f:
        reg = json.load(f)
    today = datetime.date.today().isoformat()
    due = [it for it in reg.get("items", [])
           if it["status"] == "pending" and (force or it["check_at"] <= today)]
    if not due:
        return
    print("\n" + "=" * 72)
    print("🎯 自动对答案")
    print("=" * 72)
    for it in due:
        hits = [p for p in posts
                if it.get("match") and it["match"] in p["title"]]
        if len(hits) > 1:
            # match 写宽了会命中别的集（例如 "快挂" 会命中扁带那条）。对错集的
            # 数据比不对答案更糟：取标题最短的一条，并提示把 match 改精确。
            hits.sort(key=lambda p: len(p["title"]))
            print(f"⚠️ {it['title']} 的 match「{it['match']}」命中 {len(hits)} 条作品，"
                  f"已取最精确的一条：{hits[0]['title'][:30]}")
            print(f"   请到 data/prediction_registry.json 把该条 match 改长、改唯一。")
        hit = hits[0] if hits else None
        if not hit:
            print(f"\n⏳ {it['title']}  —— 还没发（计划 {it['published']}）")
            continue
        print(f"\n📌 {it['title']}   （对答案日 {it['check_at']}）")
        for mk, pred in it.get("metrics", {}).items():
            # 优先取已解析好的 num，raw 只作兜底，避免再踩 "3.3万" 换算
            act = (hit.get("num") or {}).get(mk, hit.get("raw", {}).get(mk, "-"))
            an = num(act)
            ok = ""
            if isinstance(pred, (int, float)) and an is not None:
                dev = (an - pred) / pred * 100
                ok = f"  偏差 {dev:+.1f}%"
                rng = (it.get("range") or {}).get(mk)
                if rng:
                    ok += "  ❌ 出区间" if not (rng[0] <= an <= rng[1]) else "  ✅ 在区间"
            print(f"     {mk:<8} 预测 {str(pred):<8} 实测 {str(act):<8}{ok}")


def main():
    args = sys.argv[1:]
    login_only = "--login-only" in args
    headless = "--headless" in args
    # --auto：无人值守模式（计划任务用）。没登录就快速失败，不干等 6 分钟
    auto = "--auto" in args

    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            USER_DATA,
            channel="msedge",
            headless=headless,
            viewport={"width": 1600, "height": 1000} if headless else None,
            args=[] if headless else ["--start-maximized"],
        )
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=90000)

        if not _wait_login(page, ctx, timeout=20 if auto else 360):
            print("❌ 等待登录超时（6 分钟）。请重跑本脚本并完成登录。")
            ctx.close()
            sys.exit(1)

        if login_only:
            print("✅ 已登录。登录态已保存，浏览器保持打开，可手动关闭。")
            ctx.close()
            return

        print("📡 正在抓取抖音创作者中心…")
        inner = scrape(page)
        posts = parse(inner["cards"])
        print(f"   ✅ 抓到 {len(posts)} 条作品")
        if not posts:
            print("⚠️ 抓到 0 条 —— 可能登录态过期或页面结构变化，请重登后重试。")
            ctx.close()
            sys.exit(1)

        path = save(posts)

        if "--table" in args or True:
            print_table(posts)

        auto_check(posts, force="--force-check" in args)

        old = last_snapshot(exclude=path)
        if old:
            print_diff(old, posts)

        ctx.close()


if __name__ == "__main__":
    main()
