# -*- coding: utf-8 -*-
"""
同一张图，出 5 版不同风格的小红书封面（1080×1440）。

用法：
  python tools/cover_5styles.py --img workspace/canva/photo_3x4.png --outdir workspace/canva

字体：msyhbd(粗)/msyh(常规)/simkai(楷体，手写感)
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FB = r"C:\Windows\Fonts\msyhbd.ttc"
FR = r"C:\Windows\Fonts\msyh.ttc"
FK = r"C:\Windows\Fonts\simkai.ttf"
W, H = 1080, 1440
YELLOW = (255, 199, 44)
INK = (11, 13, 16)
CREAM = (244, 242, 236)
WHITE = (255, 255, 255)


def font(size, kind="bold"):
    p = {"bold": FB, "reg": FR, "kai": FK}.get(kind, FB)
    if not os.path.exists(p):
        p = FB
    return ImageFont.truetype(p, size)


def cover(img, size=(W, H)):
    iw, ih = img.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = img.resize((nw, nh), Image.LANCZOS)
    x0, y0 = (nw - tw) // 2, (nh - th) // 2
    return im.crop((x0, y0, x0 + tw, y0 + th))


def darken(im, top=0.15, bottom=0.62):
    """底部渐变压暗"""
    g = Image.new("L", (1, H))
    for y in range(H):
        t = y / (H - 1)
        v = int(255 * (top + (bottom - top) * (t ** 1.4)))
        g.putpixel((0, y), v)
    mask = g.resize((W, H))
    black = Image.new("RGB", (W, H), (0, 0, 0))
    return Image.composite(black, im, mask)


def text_stroke(d, xy, s, f, fill=WHITE, sw=8, stroke=(0, 0, 0), anchor=None):
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke, anchor=anchor)


def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f)
    return b[2] - b[0]


def wrap(d, s, f, maxw):
    lines, cur = [], ""
    for ch in s:
        if tw(d, cur + ch, f) <= maxw:
            cur += ch
        else:
            lines.append(cur); cur = ch
    if cur:
        lines.append(cur)
    return lines


def style1(photo, d, cv):
    """白卡片答案型（学数据最好的『圆环』文章封面）"""
    cv.paste(Image.new("RGB", (W, H), (252, 252, 250)), (0, 0))
    # 顶部装饰条
    d.rectangle([0, 0, W, 14], fill=YELLOW)
    f_kick = font(34, "bold")
    d.text((64, 56), "顶绳建站 07/11  ·  小红书", font=f_kick, fill=(150, 152, 158))
    f1 = font(112, "bold")
    y = 120
    for line in ["快挂能不能", "做顶站？"]:
        d.text((60, y), line, font=f1, fill=INK)
        y += 128
    # 绿色信息条
    d.rectangle([60, y + 18, W - 60, y + 104], fill=(20, 120, 70))
    d.text((84, y + 32), "两把快挂 + 两个挂片 = 临时顶站", font=font(40, "bold"), fill=WHITE)
    # 照片
    p = cover(photo).crop((0, 120, W, 1440)).resize((W, 700))
    cv.paste(p, (0, y + 130))
    # 红圈
    d.ellipse([420, y + 300, 660, y + 500], outline=(230, 40, 40), width=10)
    # 底部红字
    f2 = font(96, "bold")
    text_stroke(d, (60, 1250), "只做预均衡", f2, fill=(230, 40, 40), sw=2, stroke=(255, 255, 255))
    d.text((60, 1362), "跟攀/临时用，别当日常站", font=font(34, "reg"), fill=(70, 72, 78))


def style2(photo, d, cv):
    """深色电影感"""
    im = darken(cover(photo), 0.38, 0.76)
    cv.paste(im, (0, 0))
    d.text((60, 62), "顶绳季  07/11", font=font(32, "bold"), fill=(235, 235, 235))
    d.text((W - 250, 62), "新手必看", font=font(30, "bold"), fill=(235, 235, 235))
    f = font(132, "bold")
    y1, y2 = 900, 1046
    text_stroke(d, (60, y1), "两把快挂", f, WHITE, 10)
    text_stroke(d, (60, y2), "也能做顶站", f, WHITE, 10)
    # 黄色强调一块
    d.text((60, y2), "也能", font=f, fill=WHITE, stroke_width=10, stroke_fill=(0, 0, 0))
    # 底部
    d.rectangle([64, 1230, 180, 1242], fill=YELLOW)
    d.text((64, 1266), "快、通用，但只预均衡", font=font(38, "reg"), fill=(225, 225, 228))


def style3(photo, d, cv):
    """黄黑警示型（左黄右图）"""
    cv.paste(Image.new("RGB", (W, H), (6, 6, 8)), (0, 0))
    lw = 430
    d.rectangle([0, 0, lw, H], fill=YELLOW)
    f = font(120, "bold")
    lines = ["两把", "快挂", "就够"]
    y = 200
    for s in lines:
        d.text((56, y), s, font=f, fill=INK)
        y += 150
    d.text((56, y + 40), "顶绳建站 ③", font=font(40, "bold"), fill=(60, 60, 60))
    d.text((56, y + 100), "07/11", font=font(40, "bold"), fill=(60, 60, 60))
    p = cover(photo).crop((260, 0, 1080, 1440)).resize((650, 1440))
    cv.paste(p, (lw, 0))
    # 底部黑条
    d.rectangle([lw, 1210, W, 1440], fill=(6, 6, 8))
    d.text((lw + 40, 1250), "只做预均衡", font=font(64, "bold"), fill=WHITE)
    d.text((lw + 40, 1336), "跟攀/临时站才用", font=font(32, "reg"), fill=(180, 182, 188))


def style4(photo, d, cv):
    """杂志分栏（上图下米白）"""
    p = cover(photo).crop((0, 0, W, 900)).resize((W, 760))
    cv.paste(p, (0, 0))
    d.rectangle([0, 760, W, H], fill=CREAM)
    d.rectangle([0, 758, W, 766], fill=YELLOW)
    d.text((64, 800), "建站  ·  顶绳季 07/11", font=font(30, "bold"), fill=(120, 120, 116))
    f = font(104, "bold")
    d.text((60, 862), "快挂建站", font=f, fill=INK)
    d.text((60, 982), "只做预均衡", font=f, fill=INK)
    d.rectangle([64, 1112, 300, 1118], fill=(20, 120, 70))
    d.text((64, 1140), "两把快挂 + 两个挂片，", font=font(38, "reg"), fill=(60, 62, 66))
    d.text((64, 1188), "最快的临时顶站做法。", font=font(38, "reg"), fill=(60, 62, 66))
    d.text((W - 190, 1350), "峰 · 攀岩笔记", font=font(28, "reg"), fill=(150, 150, 146))


def style5(photo, d, cv):
    """手写标注型（楷体 + 圈注 + 便签）"""
    cv.paste(cover(photo), (0, 0))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dv = ImageDraw.Draw(ov)
    dv.rectangle([0, 0, W, H], fill=(0, 0, 0, 60))
    cv.paste(Image.alpha_composite(cv.convert("RGBA"), ov).convert("RGB"), (0, 0))
    f = font(132, "kai")
    text_stroke(d, (60, 780), "两把快挂", f, WHITE, 9)
    text_stroke(d, (60, 930), "也能做顶站", f, WHITE, 9)
    # 手写圈
    d.arc([330, 470, 640, 780], 250, 430, fill=(255, 90, 90), width=12)
    d.arc([60, 940, 440, 1180], 200, 380, fill=YELLOW, width=10)
    # 便签
    d.rounded_rectangle([56, 1130, W - 56, 1320], radius=18, fill=(255, 240, 180))
    d.text((92, 1160), "但只能做预均衡，锁门要相对。", font=font(40, "kai"), fill=(70, 50, 10))
    d.text((92, 1224), "跟攀、临时站用它；日常还是扁带/辅绳稳。", font=font(34, "kai"), fill=(90, 70, 30))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img", required=True)
    ap.add_argument("--outdir", default=r"D:\骄峰运营\workspace\canva")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    photo = Image.open(a.img).convert("RGB")

    makers = [
        ("风格1_白卡片答案", style1),
        ("风格2_深色电影", style2),
        ("风格3_黄黑警示", style3),
        ("风格4_杂志分栏", style4),
        ("风格5_手写标注", style5),
    ]
    for name, fn in makers:
        cv = Image.new("RGB", (W, H), (0, 0, 0))
        d = ImageDraw.Draw(cv)
        fn(photo, d, cv)
        out = os.path.join(a.outdir, f"{name}.png")
        cv.save(out)
        print("✅", out)


if __name__ == "__main__":
    main()
