# -*- coding: utf-8 -*-
r"""
封面模板生成器（小红书 / 抖音通用 3:4，1080×1440）

用法：
  python cover_gen.py <帧图.png> <输出.png> "<主标题|主标题2>" "<副标题>" "<角标>" [--accent=#FFD400]

约定：
  - 输入帧建议 1080×1920（竖屏成片抽帧），这里会自动裁成顶部 1080×1440（避开成片底部字幕）
  - 主标题用「|」分成最多 2 行；副标题 1 行；角标 1 行
  - 字体：微软雅黑粗体（本机 C:\Windows\Fonts\msyhbd.ttc）
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1440
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"


def f(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def fit_frame(path):
    im = Image.open(path).convert("RGB")
    # 取顶部 3:4：从 1080×1920 里裁 y=0..1440
    iw, ih = im.size
    if ih >= iw * 4 / 3:
        im = im.crop((0, 0, iw, int(iw * 4 / 3)))
    else:
        im = im.resize((W, H))
    return im.resize((W, H), Image.LANCZOS)


def gradient(w, h, top=0, bottom=215):
    g = Image.new("L", (1, h))
    for y in range(h):
        g.putpixel((0, y), int(top + (bottom - top) * (y / (h - 1))))
    return g.resize((w, h))


def rounded(draw, xy, r, fill):
    draw.rounded_rectangle(xy, radius=r, fill=fill)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    accent = "#FFD400"
    for a in sys.argv[1:]:
        if a.startswith("--accent="):
            accent = a.split("=", 1)[1]
    if len(args) < 5:
        print(__doc__)
        sys.exit(1)
    frame_path, out_path, titles, sub, badge = args[:5]
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    im = fit_frame(frame_path).convert("RGBA")
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # 底部渐变（让大字可读）
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    grad.putalpha(gradient(W, H, 0, 225))
    # 渐变只保留下半部分渐入
    gmask = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(gmask)
    for y in range(820, H):
        a = int(225 * ((y - 820) / (H - 820)) ** 1.15)
        gd.line([(0, y), (W, y)], fill=a)
    grad.putalpha(gmask)
    im = Image.alpha_composite(im, grad)

    d = ImageDraw.Draw(im)

    # 顶部轻渐变 + 角标
    top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(top)
    for y in range(260):
        td.line([(0, y), (W, y)], fill=(0, 0, 0, int(120 * (1 - y / 260))))
    im = Image.alpha_composite(im, top)
    d = ImageDraw.Draw(im)

    bf = f(34, True)
    bw = d.textlength(badge, font=bf)
    rounded(d, (46, 46, 46 + bw + 56, 46 + 62), 16, (0, 0, 0, 150))
    d.text((74, 58), badge, font=bf, fill=(255, 255, 255, 235))

    # 主标题（最多两行），从下往上排
    lines = [t.strip() for t in titles.split("|") if t.strip()]
    title_size = 152 if len(lines) <= 2 else 120
    tf = f(title_size, True)
    line_h = int(title_size * 1.18)
    sub_f = f(56, True)
    sub_h = 92

    total_h = line_h * len(lines) + (sub_h if sub else 0)
    y0 = H - 96 - total_h

    for i, line in enumerate(lines):
        x = 62
        y = y0 + i * line_h
        # 阴影
        d.text((x + 4, y + 8), line, font=tf, fill=(0, 0, 0, 170),
               stroke_width=10, stroke_fill=(0, 0, 0, 170))
        d.text((x, y), line, font=tf, fill=(255, 255, 255, 255),
               stroke_width=10, stroke_fill=(0, 0, 0, 210))

    if sub:
        y = y0 + line_h * len(lines) + 18
        # 强调条
        d.rounded_rectangle((62, y + 8, 62 + 12, y + sub_h - 26), radius=6,
                            fill=accent)
        d.text((96, y), sub, font=sub_f, fill=(255, 255, 255, 255),
               stroke_width=8, stroke_fill=(0, 0, 0, 200))

    im.convert("RGB").save(out_path, quality=95)
    print("OK", out_path, im.size)


if __name__ == "__main__":
    main()
