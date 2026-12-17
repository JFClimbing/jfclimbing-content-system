#!/usr/bin/env python3
"""封面 5 种类型模板 v1 —— 参考跨平台高点击封面公式 + 本账号数据（2026-10-26）

网络侧依据（搜狗/公众号/知乎检索，2026-10-26）：
  · 教程类 = 操作画面 + 步骤数字；口播类 = 人物表情 + 大字标题；好物类 = 产品特写 + 核心卖点
  · 小红书爆款封面公式：大字报 / 钩子 / 留白 / 对比 / 数字 / 深色 / 合集
  · 文字要大（≥画面宽 1/8）、层级分明、单句 ≤ 12 字、字不压主体

本账号数据（26 条图文，封面点击中位 3.11%）：
  · 高点击：单品特写 + 6~10 字白字 + 压暗底 + 一句「坑/后果」（14.29% / 6.19% / 5.81%）
  · 低点击：多物体并排 + 主体 <25% + 绿底同色 + 长句（0.00%~0.01%）

五种类型：
  A 大字报      —— 大字占画面 45%，实拍只当底（最强注意力）
  B 人物表情    —— 脸 + 大字 + 手/物入镜（口播/真人感）
  C 对比分屏    —— 左 ✗ 右 ✓，或 A 法 vs B 法（选择/纠错）
  D 数字清单    —— 大数字 + 3 条短清单（教程/步骤）
  E 特写圈选    —— 局部特写 + 红圈/箭头 + 一句后果（细节/避坑）

用法:
  python tools/cover_types.py --demo          # 出 5 张样张（封面_2026-10-26/）
  python tools/cover_types.py --type A --img x.png --l1 扁带最快 --l2 也最坑 --out a.png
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
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
OUT_DIR = r"D:\骄峰运营\野攀拍摄_可发微信\封面_2026-10-26"
TMP = r"C:\Users\JF\AppData\Local\Temp\cover_types_frames"


# ---------- 基础工具 ----------
def frame_from_video(video, t, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        return out
    probe = subprocess.run([r"D:\kdenlive_app\bin\ffprobe.exe", "-v", "error",
                            "-select_streams", "v:0", "-show_entries", "stream=width,height",
                            "-of", "csv=p=0", video], capture_output=True, text=True, encoding="utf-8", errors="replace")
    sw, sh = [int(x) for x in probe.stdout.strip().split(",")[:2]]
    if sh >= sw:
        vf = f"crop={sw}:{int(sw*4/3)}:0:0,scale={W}:{H}"
    else:
        cw = int(sh * 3 / 4)
        vf = f"crop={cw}:{sh}:({sw}-{cw})/2:0,scale={W}:{H}"
    subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", str(t), "-i", video,
                    "-frames:v", "1", "-vf", vf, out], check=True)
    return out


def font(size, bold=True):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def tw(d, s, f):
    return d.textlength(s, font=f)


def stroke(d, xy, s, f, fill=(255, 255, 255), sw=8, anchor=None):
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)


def darken(im, amount):
    return Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), amount)


def bottom_gradient(im, strength=215, start=0.42):
    g = Image.new("L", (1, im.size[1]))
    for y in range(im.size[1]):
        v = int(strength * max(0.0, (y - H * start) / (H * (1 - start))) ** 1.5)
        g.putpixel((0, y), min(255, v))
    g = g.resize(im.size)
    return Image.composite(Image.new("RGB", im.size, (0, 0, 0)), im, g)


def badge(d, text, x=60, y=60, fs=38):
    f = font(fs)
    w = int(tw(d, text, f)) + 52
    d.rounded_rectangle([x, y, x + w, y + 84], radius=16, fill=(0, 0, 0))
    d.text((x + 26, y + 14), text, font=f, fill=(255, 255, 255))


# ---------- A 大字报 ----------
def type_A(bg, l1, l2, badge_text, out):
    im = darken(Image.open(bg).convert("RGB").resize((W, H)), 0.42)
    d = ImageDraw.Draw(im)
    badge(d, badge_text)
    f = font(186)
    total = 2 * 196
    y0 = int(H * 0.36 - total / 2) + 60
    for i, s in enumerate([l1, l2]):
        w = tw(d, s, f)
        stroke(d, ((W - w) / 2, y0 + i * 196), s, f, sw=14)
    # 底部细线 + 一行小字
    d.rectangle([90, H - 210, 90 + 120, H - 198], fill=(255, 200, 40))
    f2 = font(44)
    d.text((90, H - 176), "跟教练练 · 别自己上手", font=f2, fill=(235, 235, 235))
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- B 人物表情 ----------
def type_B(bg, l1, l2, hook, badge_text, out):
    im = darken(Image.open(bg).convert("RGB").resize((W, H)), 0.12)
    im = bottom_gradient(im, 235, 0.50)
    d = ImageDraw.Draw(im)
    badge(d, badge_text)
    f1, f2 = font(124), font(124)
    y2 = H - 400
    for s, f, y in ((l1, f1, y2 - 150), (l2, f2, y2)):
        w = tw(d, s, f)
        stroke(d, ((W - w) / 2, y), s, f, sw=11)
    fh = font(52)
    hw = tw(d, hook, fh)
    bx = (W - hw - 70) / 2
    by = y2 + 160
    d.rectangle([bx, by + 6, bx + 12, by + 64], fill=(255, 200, 40))
    stroke(d, (bx + 28, by), hook, fh, sw=5)
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- C 对比分屏 ----------
def type_C(bg_l, bg_r, lab_l, lab_r, badge_text, out, top="两种建站，差在哪"):
    lw = int(W * 0.5)
    left = Image.open(bg_l).convert("RGB").resize((lw, H))
    right = Image.open(bg_r).convert("RGB").resize((W - lw, H))
    left = Image.blend(left, Image.new("RGB", left.size, (120, 0, 0)), 0.32)
    right = Image.blend(right, Image.new("RGB", right.size, (0, 60, 0)), 0.25)
    im = Image.new("RGB", (W, H))
    im.paste(left, (0, 0))
    im.paste(right, (lw, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([lw - 3, 0, lw + 3, H], fill=(255, 255, 255))
    badge(d, badge_text)
    # 顶部对比标题
    f = font(96)
    w = tw(d, top, f)
    d.rounded_rectangle([(W - w) / 2 - 34, 168, (W + w) / 2 + 34, 300], radius=18, fill=(0, 0, 0))
    stroke(d, ((W - w) / 2, 190), top, f, sw=8)
    # ✗ / ✓
    for x, mark, col in ((lw // 2, "×", (255, 80, 80)), (lw + (W - lw) // 2, "√", (90, 230, 120))):
        fm = font(190)
        mw = tw(d, mark, fm)
        stroke(d, (x - mw / 2, 430), mark, fm, fill=col, sw=10)
    # 左右标签
    fl = font(58)
    for x0, txt, col in ((lw // 2, lab_l, (255, 235, 235)), (lw + (W - lw) // 2, lab_r, (230, 255, 235))):
        for i, line in enumerate(txt.split("\n")):
            lw2 = tw(d, line, fl)
            stroke(d, (x0 - lw2 / 2, 800 + i * 78), line, fl, fill=col, sw=6)
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- D 数字清单 ----------
def type_D(bg, big, items, hook, badge_text, out):
    im = darken(Image.open(bg).convert("RGB").resize((W, H)), 0.45)
    d = ImageDraw.Draw(im)
    badge(d, badge_text)
    # 左侧大数字
    fn = font(520)
    stroke(d, (70, 250), big, fn, sw=16)
    d.rectangle([96, 880, 96 + 90, 894], fill=(255, 200, 40))
    stroke(d, (120, 1010), "个坑", font(58), sw=6)
    # 右侧清单
    fi = font(58)
    for i, it in enumerate(items):
        y = 380 + i * 150
        d.ellipse([520, y + 6, 560, y + 46], fill=(255, 200, 40))
        stroke(d, (530, y + 8), str(i + 1), font(34), fill=(0, 0, 0), sw=0)
        stroke(d, (590, y), it, fi, sw=7)
    fh = font(52)
    kw = tw(d, hook, fh)
    stroke(d, ((W - kw) / 2, H - 200), hook, fh, fill=(255, 235, 150), sw=5)
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- E 特写圈选 ----------
def type_E(bg, l1, l2, circle, out, badge_text):
    im = darken(Image.open(bg).convert("RGB").resize((W, H)), 0.10)
    im = bottom_gradient(im, 160, 0.55)
    d = ImageDraw.Draw(im)
    badge(d, badge_text)
    # 红圈（cx, cy, r 为 1080×1440 坐标系）
    cx, cy, r = circle
    for k in range(3):
        d.ellipse([cx - r - k, cy - r - k, cx + r + k, cy + r + k], outline=(255, 60, 60), width=6)
    # 大字
    f = font(120)
    for s, y in ((l1, 120), (l2, 260)):
        w = tw(d, s, f)
        stroke(d, ((W - w) / 2, y), s, f, sw=11)
    im.save(out, quality=92)
    print("  ✅", out)
    return out


# ---------- demo ----------
EP = {
    "e4": r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4",
    "e5": r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4",
    "e6": r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4",
}


def demo():
    os.makedirs(OUT_DIR, exist_ok=True)
    b = lambda key, t: frame_from_video(EP[key], t, os.path.join(TMP, f"{key}_{t}.png"))
    outs = []
    # A 大字报：扁带本期
    outs.append(type_A(b("e4", 50), "扁带最快", "也最坑", "野攀从0到结组 · 顶绳季 4",
                       os.path.join(OUT_DIR, "类型A_大字报_扁带.png")))
    # B 人物表情：快挂本期（露脸）
    outs.append(type_B(b("e6", 15), "别再瞎挂", "看这三处", "锁门朝外，力才分得开",
                       "野攀从0到结组 · 顶绳季 6", os.path.join(OUT_DIR, "类型B_人物表情_快挂.png")))
    # C 对比分屏：扁带 vs 快挂
    outs.append(type_C(b("e6", 60), b("e4", 50),
                       "两把快挂\n+两个挂片\n慢、但通用",
                       "一条扁带\n+一个主锁\n快、也最常用",
                       "野攀从0到结组 · 顶绳季", os.path.join(OUT_DIR, "类型C_对比分屏_扁带vs快挂.png"),
                       top="两种建站，选哪个"))
    # D 数字清单：辅绳三道检查
    outs.append(type_D(b("e5", 60), "3",
                       ["两个挂片都挂上", "绳尾一定打结", "锁门朝外"],
                       "少一条，站就白搭", "野攀从0到结组 · 顶绳季 5",
                       os.path.join(OUT_DIR, "类型D_数字清单_辅绳三查.png")))
    # E 特写圈选：锁门朝向
    outs.append(type_E(b("e4", 50), "锁门朝里", "受力全废",
                       (455, 700, 130),
                       os.path.join(OUT_DIR, "类型E_特写圈选_锁门朝向.png"),
                       "野攀从0到结组 · 顶绳季"))
    return outs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--type", default="")
    ap.add_argument("--img"); ap.add_argument("--img2")
    ap.add_argument("--l1", default=""); ap.add_argument("--l2", default="")
    ap.add_argument("--hook", default=""); ap.add_argument("--badge", default="野攀从0到结组")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.demo:
        demo()
        return
    if not a.type or not a.out:
        ap.error("--type A/B/C/D/E 与 --out 必填，或用 --demo")
    t = a.type.upper()
    if t == "A":
        type_A(a.img, a.l1, a.l2, a.badge, a.out)
    elif t == "B":
        type_B(a.img, a.l1, a.l2, a.hook, a.badge, a.out)
    elif t == "C":
        type_C(a.img, a.img2, a.l1, a.l2, a.badge, a.out)
    elif t == "E":
        type_E(a.img, a.l1, a.l2, (700, 760, 190), a.out, a.badge)
    else:
        ap.error("D 类型请直接用 demo 或改脚本")


if __name__ == "__main__":
    main()
