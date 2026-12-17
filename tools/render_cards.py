#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第三期 T2 两个结 · 字幕卡批量渲染（Kdenlive/剪映通用）

读 tools/cards_data.py 里的卡片定义，输出 1080x1920 透明 PNG 到
workspace/第三期/cards/，并生成一张联系表 cards_contact_sheet.png。

用法：
  python tools/render_cards.py
依赖：Pillow（本机已装 12.3.0）
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"   # 微软雅黑 Bold
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
OUT_DIR = r"D:\骄峰运营\workspace\第三期\cards"
SAFE_X = 60
MAX_TEXT_W = W - 2 * SAFE_X - 40  # 940

WHITE = (255, 255, 255, 255)
RED = (255, 72, 72, 255)


def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def measure(text, fnt):
    box = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def fit(text, size, max_w=MAX_TEXT_W):
    """字号自适应：从 size 往下缩，直到一行放得进 max_w"""
    s = size
    while s > 28:
        if measure(text, font(s)) <= max_w:
            return s
        s -= 2
    return s


def draw_line(layer, xy, text, fnt, color=WHITE, stroke=7):
    d = ImageDraw.Draw(layer)
    d.text(xy, text, font=fnt, fill=color, stroke_width=stroke, stroke_fill=(0, 0, 0, 235))


def compose(lines, sizes, align="center", anchor_y=1400, source=None, line_colors=None):
    """lines: list[str]；line_colors: list[color] 可选"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # 1) 预排：每行字号（自适应）+ 行高
    rows = []
    for i, text in enumerate(lines):
        size = fit(text, sizes[i] if i < len(sizes) else sizes[-1])
        fnt = font(size)
        h = int(size * 1.30)
        rows.append([fnt, size, h])
    total_h = sum(r[2] for r in rows)
    y = anchor_y - total_h // 2
    # 2) 阴影层（模糊）+ 文字层
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for i, text in enumerate(lines):
        fnt, size, h = rows[i]
        color = (line_colors[i] if line_colors and i < len(line_colors) else WHITE)
        tw = measure(text, fnt)
        if align == "center":
            x = (W - tw) // 2
        elif align == "left":
            x = SAFE_X + 10
        else:
            x = (W - tw) // 2
        draw_line(shadow, (x, y + 6), text, fnt, color=(0, 0, 0, 190), stroke=8)
        draw_line(text_layer, (x, y), text, fnt, color=color)
        y += h
    shadow = shadow.filter(ImageFilter.GaussianBlur(7))
    img = Image.alpha_composite(img, shadow)
    img = Image.alpha_composite(img, text_layer)
    # 3) 出处小字（右下，12px 半透明）
    if source:
        d = ImageDraw.Draw(img)
        f_src = font(22, bold=False)
        tw = measure(source, f_src)
        d.text((W - SAFE_X - tw, H - 240), source, font=f_src, fill=(255, 255, 255, 110),
               stroke_width=3, stroke_fill=(0, 0, 0, 120))
    return img


def render_corner_badge(text):
    """左上角角标：半透明黑底 + 48px 白字"""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fnt = font(44)
    tw = measure(text, fnt)
    pad = 18
    d = ImageDraw.Draw(img)
    x, y = SAFE_X, 190
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + 66], radius=12, fill=(0, 0, 0, 120))
    d.text((x + pad, y + 8), text, font=fnt, fill=(255, 255, 255, 215))
    return img


# ── 卡片定义（按时间线顺序；对齐 v5 §4 字幕卡全表）──────────────────────────
# kind: bottom=中下（主卡区 y≈1350）/ center=居中（y≈960）/ left=左侧竖排
CARDS = [
    ("00_卡0",  ["攀岩绑绳", "第一个结"], [104, 104], "bottom", None),
    ("01_卡0b", ["官方只推荐一个", "为什么？"], [92, 92], "bottom", None),
    ("02_卡1",  ["攀爬端只有一个动作", "把绳，连到你自己身上"], [84, 76], "bottom", None),
    ("03_卡1b", ["全片两个结", "八字结 · 布林结"], [96, 84], "bottom", None),
    ("04_卡A",  ["① 离绳头留够长度，编一个 8", "② 绳头穿进安全带前面的环",
                  "③ 原路反向编回来", "④ 拉紧，止结贴住"], [56, 56, 56, 56], "left", None),
    ("05_卡2",  ["选它", "不是因为它结实"], [104, 84], "bottom", None),
    ("06_卡B",  ["官方原话：结的强度", "不是唯一标准", "好的结还要好打、好检查"],
     [72, 72, 72], "center", "FFME · 技术卡"),
    ("07_卡2b", ["官方标准：八字结"], [80], "bottom", None),
    ("08_卡3",  ["打完，查三处"], [88], "bottom", None),
    ("09_卡C1", ["① 整个结编织完整了吗"], [68], "bottom", None),
    ("10_卡C2", ["② 有没有半个渔人结", "锁住它、紧贴着它"], [68, 68], "bottom", None),
    ("11_卡C3", ["③ 安全带那两个环", "勒紧了吗"], [68, 68], "bottom", None),
    ("12_卡4",  ["但它有个毛病", "吃过力，可能很难解"], [96, 76], "bottom", None),
    ("13_卡D",  ["官方写的两个原因", "· 绳股没平行好", "· 绳子湿了"],
     [72, 68, 68], "center", "FFME · 技术卡"),
    ("14_卡E1", ["① 绳上打一个圈", "② 绳头从下面穿上来，绕过主绳",
                  "③ 再从圈里穿回去，拉紧"], [56, 56, 56], "left", None),
    ("15_卡E2", ["④ 后面加一个备份结 ← 必须", "⑤ 绳尾从圈里穿回，藏进圈内"],
     [56, 56], "left", None),
    ("16_卡5",  ["布林结的长处", "正好相反：好解"], [96, 84], "bottom", None),
    ("17_卡F",  ["官方原文：布林结的止结", "是强制的"], [70, 78], "center", "Petzl · 结表"),
    ("18_卡5b", ["不是建议", "是必须"], [96, 96], "bottom", None),
    ("19_卡G1", ["有人问：怎么不真摔一次", "因为顶绳掉下来，绳几乎吃不到力"],
     [64, 64], "center", None),
    ("20_卡G2", ["真想测，得看先锋冲坠", "——先锋季"], [80, 80], "bottom", None),
    ("21_卡6",  ["官方标准", "八字结", "布林结 + 必须加备份"],
     [72, 88, 72], "center", None),
    ("22_卡7",  ["下一期", "岩壁上那个站，到底长什么样"], [88, 72], "bottom", None),
    ("23_卡7b", ["你打八字还是布林？", "评论区"], [80, 64], "bottom", None),
]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    thumbs = []
    for name, lines, sizes, align, source in CARDS:
        if name == "15_卡E2":
            # 「必须」标红：整行白色 + 红色片段重绘
            img = compose(lines, sizes, align, anchor_y=1400, source=None)
            d = ImageDraw.Draw(img)
            # 计算行位置：左侧竖排两行，第 1 行末尾追加红色「必须」
            fnt = font(fit(lines[0], 56))
            tw_all = measure(lines[0], fnt)
            y0 = 1400 - int(56 * 1.30 * 2) // 2
            d.text((SAFE_X + 10 + tw_all - measure("必须", fnt), y0), "必须",
                   font=fnt, fill=RED, stroke_width=7, stroke_fill=(0, 0, 0, 235))
        else:
            anchor = 960 if align == "center" else 1400
            img = compose(lines, sizes, align, anchor_y=anchor, source=source)
        img.save(os.path.join(OUT_DIR, name + ".png"))
        thumbs.append((name, img))

    # 角标
    render_corner_badge("顶绳季 · 第 3 期").save(os.path.join(OUT_DIR, "90_角标.png"))
    render_corner_badge("现场音 · 不剪辑").save(os.path.join(OUT_DIR, "91_角标_现场音.png"))

    # 联系表：深灰底，4 列
    cols = 4
    tw_, th_ = 270, 480
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw_ + 20) + 20, rows * (th_ + 34) + 20), (34, 36, 40))
    d = ImageDraw.Draw(sheet)
    f_small = font(20, bold=False)
    for i, (name, img) in enumerate(thumbs):
        thumb = img.resize((tw_, th_), Image.LANCZOS)
        bg = Image.new("RGB", (tw_, th_), (60, 72, 88))
        bg.paste(thumb, (0, 0), thumb)
        x = 20 + (i % cols) * (tw_ + 20)
        y = 20 + (i // cols) * (th_ + 34)
        sheet.paste(bg, (x, y))
        d.text((x, y + th_ + 4), name, font=f_small, fill=(220, 220, 220))
    sheet_path = os.path.join(OUT_DIR, "cards_contact_sheet.png")
    sheet.save(sheet_path)
    print(f"OK  {len(thumbs)} cards -> {OUT_DIR}")
    print(f"sheet -> {sheet_path}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
