# -*- coding: utf-8 -*-
"""
骄峰 · 封面 v5 —— 主题鲜明 + 现代黑体（Noto Sans SC Black 900），原片原色
设计要点：
  1) 字体：Noto Sans SC 可变字重，取 900（Black），不再用微软雅黑
  2) 主题：每张一个"主题词"用强调色 + 超大字号，层级只有 3 档（主题/说明/小注）
  3) 原色：不动亮度/饱和，只做底部文字区局部渐变
  4) 主页统一：角标位、标题基线、底部说明、强调色（按系列分色）
用法：
  python cover_brand3.py --demo
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1440
WHITE = (255, 255, 255)
GREY = (200, 200, 200)
YELLOW = (255, 199, 44)
ORANGE = (255, 106, 61)
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
TMP = Path(r"C:\Users\JF\AppData\Local\Temp\cover_v5")
TMP.mkdir(parents=True, exist_ok=True)
SRC = Path(r"D:\骄峰运营\workspace\hd_frames")
OUT = Path(r"D:\骄峰运营\野攀拍摄_可发微信\封面_视觉系统_v5")


def f(size, wght=900):
    ft = ImageFont.truetype(FONT, size)
    try:
        ft.set_variation_by_axes([wght])
    except Exception:
        pass
    return ft


def textw(d, s, ft):
    return d.textlength(s, font=ft)


def shadow_text(im, xy, s, ft, fill):
    from PIL import ImageFilter
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text(xy, s, font=ft, fill=(0, 0, 0, 165))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(im).text(xy, s, font=ft, fill=fill)


def prep(path):
    """裁 3:4 + 底部局部渐变；不做任何调色"""
    im = Image.open(path).convert("RGB")
    w, h = im.size
    th = int(w * H / W)
    if th <= h:
        im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    else:
        tw = int(h * W / H)
        im = im.crop(((w - tw) // 2, 0, (w + tw) // 2, h))
    im = im.resize((W, H), Image.LANCZOS)
    ov = Image.new("L", (1, H), 0)
    for y in range(H):
        p = y / H
        a = 0 if p < 0.38 else int(220 * ((p - 0.38) / 0.62) ** 1.6)
        ov.putpixel((0, y), a)
    ov = ov.resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, ov)
    q = TMP / (Path(path).stem + "_v5.png")
    im.save(q)
    return str(q)


def make(img, kick="", tag="", theme="", sub="", capt="", accent=YELLOW, out=None):
    im = Image.open(img).convert("RGBA")
    d = ImageDraw.Draw(im)

    # ── 顶部：系列 + 期数（统一锚点）
    f_series = f(28, 700)
    d.text((64, 48), kick, font=f_series, fill=(235, 235, 235))
    if tag:
        f_tag = f(30, 700)
        tw_ = textw(d, tag, f_tag)
        d.text((W - 64 - tw_, 46), tag, font=f_tag, fill=accent)

    # ── 主题词（超大，强调色）+ 说明行（白）
    f_theme = f(178, 900)
    while textw(d, theme, f_theme) > W - 128 and f_theme.size > 100:
        f_theme = f(f_theme.size - 6, 900)
    y_theme = H - 430 - f_theme.size

    # 主题前的强调竖条
    d.rectangle([64, y_theme + 16, 64 + 14, y_theme + f_theme.size - 10], fill=accent)
    shadow_text(im, (64 + 34, y_theme), theme, f_theme, accent + (255,))

    # 说明行：白字，字号小一档
    if sub:
        f_sub = f(104, 900)
        while textw(d, sub, f_sub) > W - 160 and f_sub.size > 56:
            f_sub = f(f_sub.size - 6, 900)
        y_sub = y_theme + f_theme.size + 6
        shadow_text(im, (64 + 34, y_sub), sub, f_sub, WHITE + (255,))
    else:
        y_sub = y_theme + f_theme.size

    # ── 底部：强调线 + 说明
    y = H - 120
    d.rectangle([64, y, 64 + 90, y + 8], fill=accent)
    if capt:
        f_cap = f(30, 500)
        d.text((64, y + 26), capt, font=f_cap, fill=GREY)

    rgb = im.convert("RGB")
    if out:
        rgb.save(out)
    return rgb


DEMO = [
    ("第3期_两个结", SRC / "cand_03b.png",
     dict(kick="野攀从0到结组 · 顶绳季", tag="03/11", theme="两个结", sub="打完才算会系绳",
          capt="八字结 · 布林结 · 2.7K 原片", accent=YELLOW)),
    ("第4期_扁带站", SRC / "pick_04.png",
     dict(kick="野攀从0到结组 · 顶绳季", tag="04/11", theme="扁带建站", sub="3 步连好",
          capt="最快最常用，但长度是死的", accent=YELLOW)),
    ("第5期_辅绳站", SRC / "pick_05.png",
     dict(kick="野攀从0到结组 · 顶绳季", tag="05/11", theme="辅绳建站", sub="多两个结",
          capt="双渔人结 · 8 字收口 · 主锁朝外", accent=YELLOW)),
    ("第6期_快挂站", SRC / "pick_06.png",
     dict(kick="野攀从0到结组 · 顶绳季", tag="06/11", theme="快挂建站", sub="也能做顶站",
          capt="快、通用，但只预均衡", accent=YELLOW)),
    ("第7期_上绳", SRC / "pick_07.png",
     dict(kick="野攀从0到结组 · 顶绳季", tag="07/11", theme="上绳", sub="绳怎么穿进那个环",
          capt="穿环 · 反向穿回 · 绳尾结", accent=YELLOW)),
    ("穷孩子01_装备", SRC / "pick_gear.png",
     dict(kick="穷孩子玩攀岩", tag="装备 01", theme="500 块", sub="够用吗",
          capt="便宜的能保命，贵一点省力", accent=ORANGE)),
]


def main():
    if "--demo" not in sys.argv:
        print(__doc__)
        return
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for name, src, kw in DEMO:
        p = prep(src)
        im = make(p, out=OUT / f"{name}.png", **kw)
        print("  ok", OUT / f"{name}.png")
        imgs.append(im)
    grid = Image.new("RGB", (540 * 3, 720 * 2), (8, 8, 10))
    for i, im in enumerate(imgs):
        grid.paste(im.resize((540, 720), Image.LANCZOS), ((i % 3) * 540, (i // 3) * 720))
    grid.save(OUT / "主页grid预览_v5.png")
    print("  ok grid")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
