# -*- coding: utf-8 -*-
"""
抓小红书笔记封面图 + 基础数据（浏览/赞/藏/评），用于封面诊断。

用法：
  python tools/xhs_covers.py            # 无头（登录态已存在时）
  python tools/xhs_covers.py --headed   # 有头，便于手动处理验证码

输出：
  workspace/xhs_covers/covers.json
  workspace/xhs_covers/cover_XXX.jpg
  workspace/xhs_covers/sheet_top.png / sheet_bottom.png
"""
import argparse
import io
import json
import os
import re
import sys
import time

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)

from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PROFILE = os.path.join(ROOT, ".auth-xhs")
OUT = os.path.join(ROOT, "workspace", "xhs_covers")
MANAGER_URL = "https://creator.xiaohongshu.com/new/note-manager"

NUM = re.compile(r"[\d,]+(?:\.\d+)?")


def num(s):
    m = NUM.search(s or "")
    if not m:
        return None
    try:
        return int(float(m.group(0).replace(",", "")))
    except Exception:
        return None


EXTRACT_JS = r"""
() => {
  const cards = [...document.querySelectorAll('div.note-card')];
  const out = [];
  for (const c of cards) {
    const t = c.innerText || '';
    const txt = t.split('\n').map(s => s.trim()).filter(Boolean);
    // 第一张图（封面）
    const imgs = [...c.querySelectorAll('img')].map(i => ({src: i.currentSrc || i.src || '', w: i.naturalWidth, h: i.naturalHeight}));
    const img = imgs.sort((a,b) => (b.w*b.h) - (a.w*a.h))[0] || null;
    out.push({text: txt.join(' | '), cover: img ? img.src : ''});
  }
  return out;
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--headed", action="store_true")
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)

    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            PROFILE,
            channel="msedge",
            headless=not args.headed,
            viewport={"width": 1440, "height": 1000},
        )
        page = ctx.new_page()
        page.goto(MANAGER_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        print("url:", page.url, flush=True)

        # 滚动加载全部
        prev = 0
        for i in range(25):
            page.mouse.wheel(0, 2200)
            page.wait_for_timeout(900)
            raw = page.evaluate(EXTRACT_JS)
            print(f"  round {i+1}: {len(raw)} cards", flush=True)
            if len(raw) == prev and i >= 2:
                break
            prev = len(raw)

        raw = page.evaluate(EXTRACT_JS)
        notes = []
        for i, it in enumerate(raw):
            txt = it.get("text", "")
            parts = [x.strip() for x in txt.split("|") if x.strip()]
            title = parts[1] if len(parts) > 1 else (parts[0] if parts else "")
            nums = [num(x) for x in parts if num(x) is not None]
            views = nums[0] if nums else None
            notes.append({
                "idx": i,
                "title": title,
                "views": views,
                "cover": it.get("cover", ""),
                "raw": parts[:6],
            })

        # 下载封面
        print(f"共 {len(notes)} 条，开始下载封面…", flush=True)
        for n in notes:
            url = n.get("cover") or ""
            if not url:
                continue
            try:
                r = ctx.request.get(url, timeout=20000)
                if r.ok:
                    body = r.body()
                    fn = f"cover_{n['idx']:03d}.jpg"
                    with open(os.path.join(OUT, fn), "wb") as f:
                        f.write(body)
                    n["file"] = fn
            except Exception as e:
                print("  ! cover fail", n["idx"], e, flush=True)

        with open(os.path.join(OUT, "covers.json"), "w", encoding="utf-8") as f:
            json.dump(notes, f, ensure_ascii=False, indent=1)
        print("saved", os.path.join(OUT, "covers.json"), flush=True)

        # 联系表：按浏览量排序，取前 6 / 后 6
        from PIL import Image, ImageDraw, ImageFont

        font_path = r"C:\Windows\Fonts\msyh.ttc"
        try:
            f_big = ImageFont.truetype(font_path, 26)
            f_sml = ImageFont.truetype(font_path, 20)
        except Exception:
            f_big = f_sml = ImageFont.load_default()

        def sheet(items, name):
            items = [x for x in items if x.get("file")]
            if not items:
                print("no files for", name)
                return
            CW, CH, PAD, BAR = 300, 400, 12, 92
            cols = 3
            rows = (len(items) + cols - 1) // cols
            W = cols * (CW + PAD) + PAD
            H = rows * (CH + BAR + PAD) + PAD
            canvas = Image.new("RGB", (W, H), (18, 20, 24))
            d = ImageDraw.Draw(canvas)
            for k, it in enumerate(items):
                r, c = divmod(k, cols)
                x = PAD + c * (CW + PAD)
                y = PAD + r * (CH + BAR + PAD)
                try:
                    im = Image.open(os.path.join(OUT, it["file"])).convert("RGB")
                    im = im.resize((CW, CH))
                    canvas.paste(im, (x, y))
                except Exception as e:
                    print("  ! img fail", it["idx"], e, flush=True)
                d.text((x, y + CH + 8), f"#{it['idx']}  {it.get('views') or '?'} 浏览", font=f_big, fill=(255, 199, 44))
                title = (it.get("title") or "")[:18]
                d.text((x, y + CH + 42), title, font=f_sml, fill=(230, 232, 236))
            canvas.save(os.path.join(OUT, name))
            print("sheet:", name, canvas.size, flush=True)

        ranked = sorted([n for n in notes if n.get("views") is not None], key=lambda x: x["views"], reverse=True)
        sheet(ranked[:9], "sheet_top.png")
        sheet(ranked[-9:], "sheet_bottom.png")
        ctx.close()


if __name__ == "__main__":
    main()
