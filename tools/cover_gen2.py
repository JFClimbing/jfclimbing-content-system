#!/usr/bin/env python3
"""抖音图文/视频封面生成器 v2 —— 单品实拍 + 黑底大字（按 10-26 封面点击数据改）

数据结论（26 条图文，封面点击中位 3.11%）：
  高点击封面：单品/少量物体特写占画面 1/2 以上、白字大字 6-10 字、背景压暗、有一句「坑/后果」小字
  低点击封面：多物体并排、主体小、绿底同色系、字是长句/两行小字、留白过多

用法:
  python tools/cover_gen2.py --img <4K帧或图> --line1 扁带建站 --line2 三步连好 \
      --hook 能调、常用，但长度是死的 --badge "顶绳季 ④" --out out.png
  python tools/cover_gen2.py --demo      # 用第四期素材生成 3 张样张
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

W, H = 1080, 1440          # 图文封面 3:4
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"


def frame_from_video(video, t, out):
    """从 4K 视频在 t 秒抽一帧，裁成 3:4 并缩放到 1080×1440。"""
    if not os.path.exists(out):
        probe = subprocess.run([r"D:\\kdenlive_app\\bin\\ffprobe.exe", "-v", "error",
                                "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                "-of", "csv=p=0", video], capture_output=True, text=True, encoding="utf-8", errors="replace")
        sw, sh = [int(x) for x in probe.stdout.strip().split(",")[:2]]
        if sh >= sw:   # 竖屏：从顶部裁 3:4，避开底部字幕
            vf = f"crop={sw}:{int(sw*4/3)}:0:0,scale={W}:{H}"
        else:          # 横屏 16:9：居中裁 3:4
            cw = int(sh * 3 / 4)
            vf = f"crop={cw}:{sh}:({sw}-{cw})/2:0,scale={W}:{H}"
        subprocess.run([FFMPEG, "-y", "-v", "error", "-ss", str(t), "-i", video,
                        "-frames:v", "1", "-vf", vf, out], check=True)
    return out


def load_font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, font):
    return draw.textlength(s, font=font)


def draw_stroke_text(draw, xy, s, font, fill=(255, 255, 255), stroke=(0, 0, 0), sw=6):
    draw.text(xy, s, font=font, fill=fill, stroke_width=sw, stroke_fill=stroke)


def make_cover(bg_path, line1, line2, hook, badge, out):
    im = Image.open(bg_path).convert("RGB").resize((W, H))

    # 1) 整体压暗 + 底部渐变，保证白字可读
    dark = Image.new("RGB", (W, H), (0, 0, 0))
    im = Image.blend(im, dark, 0.18)
    grad = Image.new("L", (1, H))
    for y in range(H):
        v = int(215 * max(0.0, (y - H * 0.42) / (H * 0.58)) ** 1.5)
        grad.putpixel((0, y), min(255, v))
    grad = grad.resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, grad)

    d = ImageDraw.Draw(im)

    # 2) 顶部系列徽标
    f_badge = load_font(FONT_BOLD, 40)
    bw = int(text_w(d, badge, f_badge)) + 56
    d.rounded_rectangle([60, 60, 60 + bw, 148], radius=18, fill=(0, 0, 0))
    d.text((88, 76), badge, font=f_badge, fill=(255, 255, 255))

    # 3) 主标题：两行大字，居中偏下
    f1 = load_font(FONT_BOLD, 132)
    f2 = load_font(FONT_BOLD, 132)
    y2 = H - 372
    y1 = y2 - 158
    for s, f, y in ((line1, f1, y1), (line2, f2, y2)):
        w = text_w(d, s, f)
        draw_stroke_text(d, ((W - w) / 2, y), s, f, sw=9)

    # 4) 黄色强调条 + 一句钩子
    f_hook = load_font(FONT_BOLD, 54)
    hw = text_w(d, hook, f_hook)
    bx = (W - hw - 70) / 2
    by = y2 + 150
    d.rectangle([bx, by + 8, bx + 12, by + 66], fill=(255, 200, 40))
    draw_stroke_text(d, (bx + 30, by), hook, f_hook, fill=(255, 255, 255), sw=5)

    im.save(out, quality=92)
    print("  ✅", out, os.path.getsize(out) // 1024, "KB")
    return out


DEMO = [
    # (素材, 秒, 标题1, 标题2, 钩子, 徽标, 输出名)
    (r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4", 50,
     "扁带建站", "三步连好", "最快最常用，但长度是死的", "野攀从0到结组 · 顶绳季 4", "第4期_扁带建站_v2.png"),
    (r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4", 60,
     "辅绳建站", "多两个结", "能调、能分力，但费事", "野攀从0到结组 · 顶绳季 5", "第5期_辅绳建站_v2.png"),
    (r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4", 60,
     "快挂建站", "预均衡一遍", "两把快挂，锁门相对", "野攀从0到结组 · 顶绳季 6", "第6期_快挂建站_v2.png"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--img")
    ap.add_argument("--line1", default="")
    ap.add_argument("--line2", default="")
    ap.add_argument("--hook", default="")
    ap.add_argument("--badge", default="野攀从0到结组")
    ap.add_argument("--out", default="")
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()

    out_dir = r"D:\骄峰运营\野攀拍摄_可发微信\封面_2026-10-24"
    os.makedirs(out_dir, exist_ok=True)

    if a.demo:
        tmp = r"C:\Users\JF\AppData\Local\Temp\cover_frames"
        os.makedirs(tmp, exist_ok=True)
        for video, t, l1, l2, hook, badge, name in DEMO:
            bg = frame_from_video(video, t, os.path.join(tmp, name.replace(".png", "_bg.png")))
            make_cover(bg, l1, l2, hook, badge, os.path.join(out_dir, name))
        return

    if not a.img:
        ap.error("给个 --img，或用 --demo")
    make_cover(a.img, a.line1, a.line2, a.hook, a.badge, a.out)


if __name__ == "__main__":
    main()
