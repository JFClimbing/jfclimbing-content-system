# -*- coding: utf-8 -*-
"""竖屏字幕带 (1080x1920, 画面 1080x1500 + 字幕带 1080x420) 样式样张生成"""
import os
from PIL import Image, ImageDraw, ImageFont

SRC = r"D:\骄峰运营\workspace\subtitle_band"
OUT = r"D:\骄峰运营\野攀拍摄_可发微信"
W, H = 1080, 1920
FRAME_H = 1500
BAND_H = H - FRAME_H          # 420
BAND_BG = (11, 13, 16)        # #0B0D10
YELLOW = (255, 199, 44)       # #FFC72C
WHITE = (255, 255, 255)
GREY = (200, 205, 202)

FONT_MED = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
FONT_BOLD = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"


def font(size, weight="Regular"):
    f = ImageFont.truetype(FONT_MED, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def cover(img, tw, th):
    """等比裁剪填满"""
    w, h = img.size
    s = max(tw / w, th / h)
    img = img.resize((int(w * s + 0.5), int(h * s + 0.5)), Image.LANCZOS)
    w, h = img.size
    l = (w - tw) // 2
    t = (h - th) // 2
    return img.crop((l, t, l + tw, t + th))


def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, radius=r, fill=fill)


def build(frame_name, out_name, idx, total, big, sub="", tag="", style="A"):
    canvas = Image.new("RGB", (W, H), BAND_BG)
    frame = Image.open(os.path.join(SRC, frame_name)).convert("RGB")
    pic = cover(frame, W, FRAME_H)
    canvas.paste(pic, (0, 0))
    d = ImageDraw.Draw(canvas)

    # 字幕带背景
    d.rectangle([0, FRAME_H, W, H], fill=BAND_BG)
    # 分隔细线
    d.rectangle([0, FRAME_H, W, FRAME_H + 2], fill=(38, 40, 46))

    top = FRAME_H + 1

    if style == "A":
        # 左上角编号
        if idx:
            f_idx = font(26, "Medium")
            d.text((56, top + 52), f"{idx:02d} / {total:02d}", font=f_idx, fill=YELLOW)
        # 大字
        f_big = font(72, "Bold")
        d.text((56, top + 104), big, font=f_big, fill=WHITE)
        # 副行
        if sub:
            f_sub = font(38, "Regular")
            d.text((56, top + 202), sub, font=f_sub, fill=GREY)
        # 底部小注
        if tag:
            f_tag = font(24, "Regular")
            d.text((56, top + 300), tag, font=f_tag, fill=(140, 146, 150))
    elif style == "B":
        # 居中单行：模拟"底部黑条字幕"
        f_big = font(66, "Medium")
        tw = d.textlength(big, font=f_big)
        x, y = (W - tw) / 2, top + 130
        d.text((x, y), big, font=f_big, fill=WHITE)
        if sub:
            f_sub = font(32, "Regular")
            tw2 = d.textlength(sub, font=f_sub)
            d.text(((W - tw2) / 2, y + 96), sub, font=f_sub, fill=GREY)
        if idx:
            f_idx = font(24, "Regular")
            s = f"{idx:02d} / {total:02d}"
            d.text(((W - d.textlength(s, font=f_idx)) / 2, top + 300), s, font=f_idx, fill=YELLOW)

    canvas.save(os.path.join(OUT, out_name), quality=95)
    return os.path.join(OUT, out_name)


if __name__ == "__main__":
    files = [
        ("f_wrong.png", "样张_字幕带A_错误示范.png", 3, 10,
         "制动手离开了绳", "松手 0.5 秒，绳就不在你手里", "错误示范 · 只比喻，不真放绳", "A"),
        ("f_steps.png", "样张_字幕带A_五步法.png", 1, 10,
         "五步不是五个动作", "提 · 压 · 握 · 换握 · 扶，是一个人连贯的动作", "正确做法 · 一镜到底", "A"),
        ("f_outdoor.png", "样张_字幕带B_居中单行.png", 0, 10,
         "ATO 保护，前三条错了后面全白搭", "术语：ATO = 管式保护器", "", "B"),
    ]
    for args in files:
        p = build(*args)
        print("OK", p, os.path.getsize(p) // 1024, "KB")

    # 拼一张对比图：左=原始（满屏画面+底部字幕），右=新版
    raw = cover(Image.open(os.path.join(SRC, "f_wrong.png")).convert("RGB"), W, H)
    d = ImageDraw.Draw(raw)
    f = ImageFont.truetype(FONT_MED, 58)
    try:
        f.set_variation_by_name("Medium")
    except Exception:
        pass
    txt = "制动手离开了绳"
    tw = d.textlength(txt, font=f)
    pad = 24
    bx0, by0 = (W - tw) / 2 - pad, H - 300
    rounded(d, [bx0, by0 - pad, bx0 + tw + pad * 2, by0 + 76 + pad], 6, (0, 0, 0))
    d.text(((W - tw) / 2, by0), txt, font=f, fill=WHITE)
    left = raw
    right = Image.open(os.path.join(OUT, "样张_字幕带A_错误示范.png")).convert("RGB")
    gap = 24
    combo = Image.new("RGB", (W * 2 + gap * 3, H + gap * 2 + 90), (24, 26, 30))
    combo.paste(left, (gap, gap + 70))
    combo.paste(right, (gap * 2 + W, gap + 70))
    dd = ImageDraw.Draw(combo)
    fl = ImageFont.truetype(FONT_MED, 44)
    try:
        fl.set_variation_by_name("Bold")
    except Exception:
        pass
    dd.text((gap + 8, 14), "旧：满屏画面 + 浮层字幕", font=fl, fill=(230, 230, 230))
    dd.text((gap * 2 + W + 8, 14), "新：画面 1080×1500 + 字幕带 1080×420", font=fl, fill=YELLOW)
    p = os.path.join(OUT, "样张_新旧对比.png")
    combo.save(p, quality=95)
    print("OK", p, os.path.getsize(p) // 1024, "KB")
