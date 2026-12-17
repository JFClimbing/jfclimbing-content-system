#!/usr/bin/env python3
"""封面 v4 · 三种更干净的风格（用户反馈 v3 太丑）

v3 的问题：黄底黑字块切成字、顶黄条像教科书标签、标题过大压满画面、底部两行小字排版乱。
v4 换成「少即是多」：一个强调色、最多两级字号、留白、细线、无描边大字。

三种风格（同一期对比用）：
  1) minimal  极简海报：全屏实拍 + 底部渐变压暗 + 左对齐二级标题 + 细黄线 + 极简角标
  2) split    色块拼贴：上 58% 干净实拍 + 下 42% 纯黑块，块内大标题（抖音知识类常见）
  3) number   大数字：整屏实拍 + 左下大数字（半透明描边）+ 右上标题（杂志感）

用法:
  python tools/cover_v4.py --demo
  python tools/cover_v4.py --style minimal --img a.png --t1 两把快挂 --t2 也能做顶站 --sub "快、通用，但只预均衡" --kick "顶绳季 06/11" --out x.png
"""
import argparse
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont, ImageFilter

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

W, H = 1080, 1440
FB = r"C:\Windows\Fonts\msyhbd.ttc"   # bold
FR = r"C:\Windows\Fonts\msyh.ttc"     # regular
FL = r"C:\Windows\Fonts\msyhl.ttc"    # light
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
OUT = r"D:\骄峰运营\野攀拍摄_可发微信\封面_2026-10-26_v4"
TMP = r"C:\Users\JF\AppData\Local\Temp\cover_v4_frames"
ACCENT = (255, 205, 40)


def frame_from_video(video, t, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        return out
    probe = subprocess.run([r"D:\kdenlive_app\bin\ffprobe.exe", "-v", "error",
                            "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", video],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    sw, sh = [int(x) for x in probe.stdout.strip().split(",")[:2]]
    if sh >= sw:
        vf = f"crop={sw}:{int(sw*4/3)}:0:0,scale={W}:{H}"
    else:
        cw = int(sh * 3 / 4)
        vf = f"crop={cw}:{sh}:({sw}-{cw})/2:0,scale={W}:{H}"
    subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", str(t), "-i", video,
                    "-frames:v", "1", "-vf", vf, out], check=True)
    return out


def f(path, size):
    return ImageFont.truetype(path, size)


def tw(d, s, fo):
    return d.textlength(s, font=fo)


def fit(d, s, path, size, maxw):
    fo = f(path, size)
    while tw(d, s, fo) > maxw and size > 24:
        size -= 2
        fo = f(path, size)
    return fo


def grad(im, start=0.45, strength=235):
    g = Image.new("L", (1, H))
    for y in range(H):
        v = int(strength * max(0.0, (y - H * start) / (H * (1 - start))) ** 1.3)
        g.putpixel((0, y), min(255, v))
    g = g.resize(im.size)
    return Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, g)


def base(bg, dark=0.16):
    im = Image.open(bg).convert("RGB").resize((W, H))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), dark)


def shadow_text(d, xy, s, fo, fill=(255, 255, 255)):
    d.text((xy[0] + 3, xy[1] + 4), s, font=fo, fill=(0, 0, 0, 140))
    d.text(xy, s, font=fo, fill=fill)


# ---------- 1) minimal ----------
def style_minimal(bg, t1, t2, sub, kick, out):
    im = grad(base(bg, 0.12), 0.42, 238)
    d = ImageDraw.Draw(im)
    fk, fs, ft = f(FL, 30), f(FR, 36), f(FB, 92)

    # 顶部：极简角标（无底色，只细白线分隔）
    d.text((72, 64), kick, font=fk, fill=(235, 235, 235))
    d.line([72, 112, 300, 112], fill=(235, 235, 235), width=2)
    d.text((W - 72 - tw(d, "新手向", fk), 64), "新手向", font=fk, fill=(200, 200, 200))

    y = int(H * 0.63)
    d.rectangle([72, y - 46, 72 + 84, y - 40], fill=ACCENT)
    ft2 = f(FB, 96)
    shadow_text(d, (72, y), t1, ft2)
    shadow_text(d, (72, y + 118), t2, ft2)
    shadow_text(d, (72, y + 258), sub, fit(d, sub, FR, 36, W - 160), fill=(230, 230, 230))
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- 2) split ----------
def style_split(bg, t1, t2, sub, kick, out):
    im = base(bg, 0.10)
    top_h = int(H * 0.58)
    d = ImageDraw.Draw(im)
    d.rectangle([0, top_h, W, H], fill=(16, 16, 18))
    d.rectangle([0, top_h, W, top_h + 6], fill=ACCENT)

    # 左上角小字
    fk = f(FL, 30)
    d.text((56, 48), kick, font=fk, fill=(240, 240, 240))
    # 右上标签
    d.text((W - 56 - tw(d, "新手向", fk), 48), "新手向", font=fk, fill=(200, 200, 200))

    # 右下大期号（很淡）
    fn = f(FB, 300)
    num = kick.split()[-1].split("/")[0] if "/" in kick else ""
    if num:
        d.text((W - 300, H - 330), num, font=fn, fill=(30, 30, 34))

    ft = f(FB, 104)
    ft = fit(d, t1 if tw(d, t1, ft) < W - 120 else t2, FB, 104, W - 120)
    d.text((56, top_h + 74), t1, font=fit(d, t1, FB, 104, W - 120), fill=(255, 255, 255))
    d.text((56, top_h + 196), t2, font=fit(d, t2, FB, 104, W - 120), fill=(255, 255, 255))
    fs = fit(d, sub, FR, 36, W - 120)
    d.text((56, top_h + 340), sub, font=fs, fill=(185, 185, 185))
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- 3) number ----------
def style_number(bg, t1, t2, sub, kick, out):
    im = grad(base(bg, 0.18), 0.30, 210)
    d = ImageDraw.Draw(im)
    # 超大淡数字（描边）
    num = kick.split()[-1].split("/")[0] if "/" in kick else "01"
    fn = f(FB, 460)
    d.text((40, H - 620), num, font=fn, fill=None, stroke_width=4, stroke_fill=(255, 255, 255))
    # 右上：细体刊头
    fk = f(FL, 30)
    head = kick.split()[0] if kick else ""
    d.text((W - 56 - tw(d, head, fk), 64), head, font=fk, fill=(220, 220, 220))
    # 标题：右对齐贴右边线
    ft = fit(d, t1 if tw(d, t1, f(FB, 84)) < W - 300 else t2, FB, 84, W - 300)
    for s, yy in ((t1, H - 760), (t2, H - 660)):
        fo = fit(d, s, FB, 84, W - 300)
        d.text((W - 80 - tw(d, s, fo), yy), s, font=fo, fill=(255, 255, 255))
    fs = fit(d, sub, FR, 34, W - 340)
    d.text((W - 80 - tw(d, sub, fs), H - 548), sub, font=fs, fill=(225, 225, 225))
    im.save(out, quality=92)
    print("  ✅", out)
    return out


EP = {
    "e4": r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4",
    "e5": r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4",
    "e6": r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4",
}

DEMO = [
    ("minimal", "e6", 60, "两把快挂", "也能做顶站", "快、通用，但只预均衡", "顶绳季 06/11"),
    ("split", "e6", 60, "两把快挂", "也能做顶站", "快、通用，但只预均衡", "顶绳季 06/11"),
    ("number", "e6", 60, "两把快挂", "也能做顶站", "快、通用，但只预均衡", "顶绳季 06/11"),
]

STYLES = {"minimal": style_minimal, "split": style_split, "number": style_number}


def demo():
    os.makedirs(OUT, exist_ok=True)
    for style, key, t, t1, t2, sub, kick in DEMO:
        bg = frame_from_video(EP[key], t, os.path.join(TMP, f"{key}_{t}.png"))
        STYLES[style](bg, t1, t2, sub, kick, os.path.join(OUT, f"风格_{style}_第6期.png"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--style", default="minimal")
    ap.add_argument("--img"); ap.add_argument("--t1"); ap.add_argument("--t2")
    ap.add_argument("--sub", default=""); ap.add_argument("--kick", default="顶绳季")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.demo:
        demo(); return
    STYLES[a.style](a.img, a.t1, a.t2, a.sub, a.kick, a.out)


if __name__ == "__main__":
    main()
