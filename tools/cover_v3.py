#!/usr/bin/env python3
"""封面 v3 · 推倒重来版（大字 + 高亮词块 + 系列黄条 + 竖排标签）

设计依据（2026-10-26）：
  1. 公开高点击公式：教程类 = 操作画面 + 步骤数字；口播 = 人物表情 + 大字；小红书七类（大字报/钩子/对比/数字/深色…）
  2. 本账号 26 条图文数据：高点击 = 单品/动作特写 + 大字号 + 深色底（14.29%）；低点击 = 多物体小字绿底（0.00%）
  3. 抖音竞品封面未抓到（网页端验证码拦截），本版先按公开公式 + 自家数据做，等对标链接再校正

结构（每张都一样，形成账号识别）：
  · 顶部黄条：系列名 + 期数（黑字）
  · 右侧竖排小标签：新手必看 / 含避坑 / 第 N 期
  · 中部两行大字，其中「关键词」做成黄底黑字块（视觉焦点）
  · 底部一句反差钩子（后果 / 反问）
  · 全屏实拍，整体压暗 25%，底部渐变压暗

用法:
  python tools/cover_v3.py --demo
  python tools/cover_v3.py --img 帧.png --l1 "扁带建站|3 步|连好" --hook "最快最常用 / 但长度是死的" --badge "顶绳季 04/11" --tag "新手必看" --out a.png
  说明：标题用 | 分成 前 + 高亮 + 后 三段
"""
import argparse
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

W, H = 1080, 1440
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
OUT_DIR = r"D:\骄峰运营\野攀拍摄_可发微信\封面_2026-10-26_v3"
TMP = r"C:\Users\JF\AppData\Local\Temp\cover_v3_frames"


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


def font(size):
    return ImageFont.truetype(FONT_BOLD, size)


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit_font(d, s, size, max_w):
    f = font(size)
    while tw(d, s, f) > max_w and size > 40:
        size -= 4
        f = font(size)
    return f, size


def stroke(d, xy, s, f, fill=(255, 255, 255), sw=10):
    d.text(xy, s, font=f, fill=fill, stroke_width=sw, stroke_fill=(0, 0, 0))


def make(bg, title_parts, hook, badge, tag, out):
    """title_parts: (前, 高亮, 后)"""
    im = Image.open(bg).convert("RGB").resize((W, H))
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.22)
    # 底部渐变
    g = Image.new("L", (1, H))
    for y in range(H):
        v = int(230 * max(0.0, (y - H * 0.50) / (H * 0.50)) ** 1.4)
        g.putpixel((0, y), min(255, v))
    g = g.resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    d = ImageDraw.Draw(im)

    # 1) 顶部黄条
    fb = font(40)
    bw = tw(d, badge, fb) + 64
    d.rectangle([0, 0, int(bw), 96], fill=(255, 205, 40))
    d.text((32, 24), badge, font=fb, fill=(0, 0, 0))

    # 2) 右侧竖排标签
    ft = font(38)
    tx, ty = W - 28, 150
    tagw = tw(d, tag, ft) + 44
    left = tx - tagw
    d.rounded_rectangle([left, ty - 14, tx, ty + 62], radius=12, fill=(0, 0, 0))
    d.text((left + 22, ty), tag, font=ft, fill=(255, 255, 255))

    # 3) 两行大字（第二行含高亮块）
    pre, hi, post = title_parts
    y_top = int(H * 0.30)
    line_h = 208
    # 第一行 = pre
    f1, s1 = fit_font(d, pre, 168, W - 160)
    w1 = tw(d, pre, f1)
    stroke(d, ((W - w1) / 2, y_top), pre, f1, sw=12)
    # 第二行 = hi(黄块) + post
    y2 = y_top + line_h
    fh, sh = fit_font(d, hi, 168, W - 420)
    fp, sp = fit_font(d, post, 150, W - 260)
    wh, wp = tw(d, hi, fh), tw(d, post, fp)
    total = wh + wp + 22
    x0 = (W - total) / 2
    pad = 22
    d.rounded_rectangle([x0 - pad, y2 - 10, x0 + wh + pad, y2 + sh + 26], radius=20, fill=(255, 205, 40))
    d.text((x0, y2), hi, font=fh, fill=(0, 0, 0))
    stroke(d, (x0 + wh + 22, y2 + (sh - sp) / 2 + 10), post, fp, sw=10)

    # 4) 底部钩子（两段，斜切背景）
    fhook, sh = fit_font(d, hook.replace(" / ", "｜"), 56, W - 180)
    lines = [x.strip() for x in hook.split(" / ")]
    yb = H - 250
    for i, ln in enumerate(reversed(lines)):
        f, _ = fit_font(d, ln, 58, W - 220)
        w = tw(d, ln, f)
        stroke(d, ((W - w) / 2, yb - i * 84), ln, f, fill=(255, 240, 190), sw=7)

    im.save(out, quality=92)
    print("  ✅", out)
    return out


EP = {
    "e4": r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4",
    "e5": r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4",
    "e6": r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4",
    "e7": r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4",
}

DEMO = [
    ("e4", 50, ("扁带建站", "3 步", "连好"), "最快最常用 / 但长度是死的", "顶绳季 04/11", "新手必看", "第4期_扁带站_v3.png"),
    ("e5", 60, ("辅绳建站", "多两个结", ""), "能调、能分力 / 但费事", "顶绳季 05/11", "含避坑", "第5期_辅绳站_v3.png"),
    ("e6", 60, ("两把快挂", "也能做顶站", ""), "快、通用 / 但只预均衡", "顶绳季 06/11", "第6期", "第6期_快挂站_v3.png"),
    ("e7", 75, ("绳穿进环", "就算完?", ""), "漏一步 / 自己可能不知道", "顶绳季 07/11", "检查三处", "第7期_上绳_v3.png"),
]


def demo():
    os.makedirs(OUT_DIR, exist_ok=True)
    for key, t, parts, hook, badge, tag, name in DEMO:
        bg = frame_from_video(EP[key], t, os.path.join(TMP, f"{key}_{t}.png"))
        make(bg, parts, hook, badge, tag, os.path.join(OUT_DIR, name))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--img"); ap.add_argument("--l1", default=""); ap.add_argument("--hook", default="")
    ap.add_argument("--badge", default="顶绳季"); ap.add_argument("--tag", default="新手必看")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.demo:
        demo(); return
    if not a.img or not a.out:
        ap.error("--img / --out 必填，或用 --demo")
    parts = (a.l1.split("|") + ["", ""])[:3]
    make(a.img, parts, a.hook, a.badge, a.tag, a.out)


if __name__ == "__main__":
    main()
