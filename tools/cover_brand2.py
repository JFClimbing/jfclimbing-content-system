# -*- coding: utf-8 -*-
"""
骄峰 · 顶绳季封面系统 v2 —— 主页统一 + 5 种类型
同一套"皮肤"：同一角标 / 同一压暗与调色 / 同一字体层级 / 同一黄关键词 / 同一底部黄线+声明
不同类型的区别只在"信息结构"：大字断言 / 对比分屏 / 数字清单 / 特写圈选 / 人物出镜

用法：
  python cover_brand2.py --demo
  python cover_brand2.py --img 帧.png --type claim --kick "顶绳季 04/11" \
      --title "扁带建站|3 步连好" --keyword "3 步" --cap "最快最常用，但长度是死的" --out out.png
"""
import argparse
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

W, H = 1080, 1440
YELLOW = (255, 199, 44)
WHITE = (255, 255, 255)
GREY = (214, 214, 214)
BLACK = (10, 10, 12)
FB = r"C:\Windows\Fonts\msyhbd.ttc"
FR = r"C:\Windows\Fonts\msyh.ttc"
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
TMP = Path(r"C:\Users\JF\AppData\Local\Temp\cover_frames")
TMP.mkdir(parents=True, exist_ok=True)


def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def title_shadow(im, xy, text, f, fill):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.text(xy, text, font=f, fill=(0, 0, 0, 150))
    lay = lay.filter(ImageFilter.GaussianBlur(9))
    im.alpha_composite(lay)
    ImageDraw.Draw(im).text(xy, text, font=f, fill=fill)


def frame_from_video(video, t=10.0, cache_key=None):
    key = f"{Path(video).stem}_{int(t)}"
    out = TMP / f"{key}.png"
    if not out.exists():
        subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", str(t), "-i", video,
                        "-frames:v", "1", "-vf", "crop=1080:1440:0:0", str(out)],
                       check=True)
    return out


def cover_crop(im):
    w, h = im.size
    th = int(w * H / W)
    if th <= h:
        im = im.crop((0, 0, w, th))
    else:
        tw_ = int(h * W / H)
        im = im.crop(((w - tw_) // 2, 0, (w + tw_) // 2, h))
    return im.resize((W, H), Image.LANCZOS)


def grade(im):
    """统一调色：压暗 + 降饱和 + 微青，保证一组封面同一张脸"""
    im = ImageEnhance.Brightness(im).enhance(0.80)
    im = ImageEnhance.Color(im).enhance(0.72)
    r, g, b = im.split()
    b = b.point(lambda v: min(255, int(v * 1.05 + 4)))
    g = g.point(lambda v: min(255, int(v * 1.01 + 2)))
    return Image.merge("RGB", (r, g, b))


def fade_bottom(im, start=0.42, dark=0.86):
    ov = Image.new("L", (1, H), 0)
    for y in range(H):
        p = y / H
        a = 0 if p < start else int(255 * dark * ((p - start) / (1 - start)) ** 1.3)
        ov.putpixel((0, y), a)
    ov = ov.resize((W, H))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(black, im, ov)


def kicker(im, text, tag=None):
    d = ImageDraw.Draw(im)
    f = font(28, bold=False)
    d.text((64, 52), text, font=f, fill=(235, 235, 235))
    if tag:
        ft = font(26, bold=False)
        w = tw(d, tag, ft)
        d.text((W - 64 - w, 52), tag, font=ft, fill=(220, 220, 220))


def bottom_rule(im, caption):
    d = ImageDraw.Draw(im)
    y = H - 156
    d.line([(64, y), (64 + 56, y)], fill=YELLOW, width=7)
    f = font(30, bold=False)
    d.text((64, y + 22), caption, font=f, fill=(208, 208, 208))


def title_block(im, title, cy=None, size=104, keyword=None, left=64, max_w=None):
    """两句式标题：'第一行|第二行'；keyword 出现在某行里时该行局部用黄色"""
    d = ImageDraw.Draw(im)
    max_w = max_w or (W - left - 56)
    lines = title.split("|")
    # 满行才缩
    for i, ln in enumerate(lines):
        f = font(size)
        while tw(d, ln, f) > max_w and size > 56:
            size -= 4
            f = font(size)
    f = font(size)
    lh = int(size * 1.22)
    total = lh * len(lines)
    y0 = cy if cy is not None else (H - 330 - total // 2)
    for i, ln in enumerate(lines):
        y = y0 + i * lh
        if keyword and keyword in ln:
            pre, _, post = ln.partition(keyword)
            x = left
            if pre:
                title_shadow(im, (x, y), pre, f, (255, 255, 255, 255))
                x += tw(d, pre, f)
            title_shadow(im, (x, y), keyword, f, YELLOW + (255,))
            x += tw(d, keyword, f)
            if post:
                title_shadow(im, (x, y), post, f, (255, 255, 255, 255))
        else:
            title_shadow(im, (left, y), ln, f, (255, 255, 255, 255))
    return y0, total


def draw_circle(im, cx, cy, r, col=(255, 70, 70)):
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (255,), width=6)
    im.alpha_composite(lay)


def chip(d, x, y, s, f, fill=(0, 0, 0, 190), col=(255, 255, 255)):
    w = tw(d, s, f)
    d.rounded_rectangle([x, y, x + w + 34, y + 58], radius=10, fill=fill)
    d.text((x + 17, y + 9), s, font=f, fill=col)


def make(img, img2=None, pregraded=False, kick=None, tag=None, title="", keyword=None, cap="", ctype="claim", circle=None):
    im = Image.open(img).convert("RGB")
    im = grade(fade_bottom(cover_crop(im))).convert("RGBA")
    d = ImageDraw.Draw(im)

    if ctype == "claim":
        kicker(im, kick, tag)
        title_block(im, title, cy=H - 520, keyword=keyword)
        bottom_rule(im, cap)

    elif ctype == "compare":
        # 左半 / 右半 上叠加对比标签
        kicker(im, kick, tag)
        d.line([(W // 2, 0), (W // 2, H)], fill=(255, 255, 255, 60), width=2)
        f = font(150)
        title_shadow(im, (150, H - 1080), "×", f, (255, 90, 90, 255))
        title_shadow(im, (W - 300, H - 1080), "√", f, (120, 235, 140, 255))
        title_block(im, title, cy=H - 470, keyword=keyword)
        bottom_rule(im, cap)

    elif ctype == "list":
        kicker(im, kick, tag)
        fnum = font(520)
        title_shadow(im, (56, H - 1050), "3", fnum, (255, 255, 255, 255))
        fitem = font(60)
        items = cap.split("；") if cap else []
        for i, it in enumerate(items[:3]):
            chip(d, W - 560, H - 1000 + i * 120, it, fitem)
        title_block(im, title, cy=H - 430, keyword=keyword)
        bottom_rule(im, "")

    elif ctype == "pin":
        kicker(im, kick, tag)
        if circle:
            draw_circle(im, circle[0], circle[1], circle[2])
        title_block(im, title, cy=H - 600, size=112, keyword=keyword)
        bottom_rule(im, cap)

    elif ctype == "face":
        kicker(im, kick, tag)
        title_block(im, title, cy=H - 470, size=110, keyword=keyword, left=W // 2 - 20, max_w=W // 2)
        bottom_rule(im, cap)

    return im.convert("RGB")


def grid(specs, out_path, cols=3, thumb=(540, 720)):
    rows = (len(specs) + cols - 1) // cols
    sheet = Image.new("RGB", (thumb[0] * cols, thumb[1] * rows), (8, 8, 10))
    for i, sp in enumerate(specs):
        im = make(**sp)
        sheet.paste(im.resize(thumb, Image.LANCZOS), ((i % cols) * thumb[0], (i // cols) * thumb[1]))
    sheet.save(out_path)
    return out_path


DEMO = [
    dict(name="第3期_两个结", img=frame_from_video(r"C:\Users\JF\Desktop\原始素材\第三期\第三期.mp4", 30),
         ctype="claim", kick="顶绳季 03/11", tag="新手必看", title="打完这两个结|你才算会系绳",
         keyword="系绳", cap="八字结 · 布林结 · 现场实拍"),
    dict(name="第4期_扁带站", img=frame_from_video(r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4", 50),
         ctype="claim", kick="顶绳季 04/11", tag="新手必看", title="扁带建站|3 步连好",
         keyword="3 步", cap="最快最常用，但长度是死的"),
    dict(name="第5期_辅绳站", img=frame_from_video(r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4", 60),
         ctype="list", kick="顶绳季 05/11", tag="含避坑", title="辅绳建站|多两个结",
         keyword="两个结", cap="双渔人结；8 字收口；主锁朝外"),
    dict(name="第6期_快挂站", img=frame_from_video(r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4", 60),
         ctype="compare", kick="顶绳季 06/11", tag="对比", title="两种建站|选哪个",
         keyword="选哪个", cap="快挂快 vs 扁带稳：看场景选，别混用"),
    dict(name="第7期_上绳", img=frame_from_video(r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4", 100),
         ctype="pin", kick="顶绳季 07/11", tag="下期预告", title="站做好了|绳怎么穿？",
         keyword="怎么穿", cap="穿环、反向穿回、绳尾结", circle=(300, 1180, 150)),
    dict(name="穷孩子01_装备", img=frame_from_video(r"C:\Users\JF\Desktop\原始素材\第二期\第二期六件套.mp4", 12),
         ctype="face", kick="穷孩子系列 01", tag="装备", title="500 块|够用吗",
         keyword="够用吗", cap="便宜的能保命，贵的省力"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--img")
    ap.add_argument("--type", default="claim")
    ap.add_argument("--kick")
    ap.add_argument("--tag")
    ap.add_argument("--title")
    ap.add_argument("--keyword")
    ap.add_argument("--cap")
    ap.add_argument("--out", default="out.png")
    a = ap.parse_args()

    if a.demo:
        out = Path(r"D:\骄峰运营\野攀拍摄_可发微信\封面_视觉系统_v2")
        out.mkdir(parents=True, exist_ok=True)
        specs = []
        for s in DEMO:
            sp = {k: v for k, v in s.items() if k != "name"}
            im = make(**sp)
            p = out / f"{s['name']}.png"
            im.save(p)
            print("  ✅", p)
            specs.append(sp)
        gp = grid(specs, out / "主页grid预览_v2.png")
        print("  ✅", gp)
        return

    im = make(a.img, kick=a.kick, tag=a.tag, title=a.title, keyword=a.keyword,
              cap=a.cap, ctype=a.type)
    im.save(a.out)
    print("  ✅", a.out)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
