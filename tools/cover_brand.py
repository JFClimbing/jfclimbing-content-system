#!/usr/bin/env python3
"""骄峰 · 顶绳季 封面视觉系统 v1（主页优先 / grid-first）

参考（用户给的 3 张主页截图，影视飓风 + 户外博主）：
  · 主页第一印象 = 一排封面的「一致性 + 可读性」，不是单张花哨
  · 共同点：① 真实画面占满 ② 2 行大标题（白/黄），字落在留白处 ③ 极少量装饰
           ④ 角上一行小字（系列/期数）⑤ 人/手/装备是唯一焦点 ⑥ 无花框、无重描边
  · 不做：黄底黑字块、贴图框、满屏小字、多物体平铺

设计锚点（每张固定，形成栏目识别）：
  · 画面：全屏实拍，人物/手部/装备占 ≥45%，主体在右，标题在左
  · 标题：2 行，108px 粗体，行距紧；第二行关键词用暖黄 #FFC72C（不用色块）
  · 角标：左上「顶绳季 04/11」28px 85% 白；右上可选标签 26px
  · 底部：一条 56px 黄线 + 一行 30px 灰白声明
  · 质感：整体压暗 22% + 轻投影（4px/模糊 10/55%）代替描边

用法:
  python tools/cover_brand.py --demo
  python tools/cover_brand.py --img a.png --t1 "扁带建站" --t2 "3 步|连好" --cap "最快最常用，但长度是死的" --kick "顶绳季 04/11" --out x.png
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
FB = r"C:\Windows\Fonts\msyhbd.ttc"
FR = r"C:\Windows\Fonts\msyh.ttc"
FL = r"C:\Windows\Fonts\msyhl.ttc"
FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
OUT = r"D:\骄峰运营\野攀拍摄_可发微信\封面_视觉系统_v1"
TMP = r"C:\Users\JF\AppData\Local\Temp\cover_brand_frames"
YELLOW = (255, 199, 44)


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


def title_shadow(im, xy, s, fo, fill):
    """轻投影文字（代替描边，比描边干净）"""
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((xy[0] + 3, xy[1] + 5), s, font=fo, fill=(0, 0, 0, 200))
    layer = layer.filter(ImageFilter.GaussianBlur(9))
    im.alpha_composite(layer)
    d = ImageDraw.Draw(im)
    d.text(xy, s, font=fo, fill=fill)


def make(bg, t1, t2, cap, kick, tag, out):
    im = Image.open(bg).convert("RGB").resize((W, H))
    im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), 0.22)
    # 底部渐变（保证标题区干净）
    g = Image.new("L", (1, H))
    for y in range(H):
        v = int(190 * max(0.0, (y - H * 0.40) / (H * 0.60)) ** 1.5)
        g.putpixel((0, y), min(255, v))
    g = g.resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, g)
    im = im.convert("RGBA")

    # 顶部角标
    d = ImageDraw.Draw(im)
    fk = f(FL, 30)
    d.text((64, 58), kick, font=fk, fill=(242, 242, 242))
    if tag:
        ftg = f(FL, 26)
        d.text((W - 64 - tw(d, tag, ftg), 60), tag, font=ftg, fill=(214, 214, 214))

    # 标题：t1 白，t2 支持 "A|B"（B 黄色）
    ft = f(FB, 112)
    while tw(d, t1, ft) > W - 128 and ft.size > 60:
        ft = f(FB, ft.size - 4)
    ft2 = f(FB, ft.size)
    y2 = int(H * 0.735)
    y1 = y2 - int(ft.size * 1.18)
    title_shadow(im, (64, y1), t1, ft, (255, 255, 255, 255))

    parts = t2.split("|")
    d = ImageDraw.Draw(im)
    if len(parts) == 2:
        a, b = parts
        fa = f(FB, ft.size)
        fb = f(FB, ft.size)
        wa, wb = tw(d, a, fa), tw(d, b, fb)
        if a and wa + wb + 10 > W - 128:
            s = int(ft.size * (W - 138) / (wa + wb))
            fa = fb = f(FB, max(60, s))
            wa, wb = tw(d, a, fa), tw(d, b, fb)
        if a:
            title_shadow(im, (64, y2), a, fa, (255, 255, 255, 255))
        title_shadow(im, (64 + (wa + 10 if a else 0), y2), b, fb, YELLOW + (255,))
    else:
        title_shadow(im, (64, y2), t2, ft2, (255, 255, 255, 255))

    # 底部：黄线 + 声明
    d = ImageDraw.Draw(im)
    d.rectangle([64, H - 132, 64 + 56, H - 126], fill=YELLOW)
    fc = f(FR, 30)
    d.text((64, H - 108), cap, font=fc, fill=(214, 214, 214))

    im.convert("RGB").save(out, quality=92)
    print("  ✅", out)
    return out


EP = {
    "e3": r"C:\Users\JF\Desktop\原始素材\第三期\第三期.mp4",
    "e4": r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4",
    "e5": r"D:\骄峰运营\成片\2026-10-21\第5期_建站②辅绳站_成片_2026-10-21.mp4",
    "e6": r"D:\骄峰运营\成片\2026-10-21\第6期_建站③快挂预均衡_用户粗剪_86s.mp4",
    "e7": r"D:\骄峰运营\成片\2026-10-21\第4期_建站①扁带站_成片_2026-10-21.mp4",
    "gear": r"C:\Users\JF\Desktop\原始素材\第二期\第二期六件套.mp4",
}

DEMO = [
    ("e3", 30, "打完这两个结", "你才算|会系绳", "八字结 · 布林结 · 现场实拍", "顶绳季 03/11", "第3期", "第3期_两个结.png"),
    ("e4", 50, "扁带建站", "3 步|连好", "最快最常用，但长度是死的", "顶绳季 04/11", "新手必看", "第4期_扁带站.png"),
    ("e5", 60, "辅绳建站", "多|两个结", "能调、能分力，但费事", "顶绳季 05/11", "含避坑", "第5期_辅绳站.png"),
    ("e6", 60, "两把快挂", "也能|做顶站", "快、通用，但只预均衡", "顶绳季 06/11", "第6期", "第6期_快挂站.png"),
    ("e7", 100, "站做好了", "绳怎么|穿", "下一步：穿环、反向穿回、绳尾结", "顶绳季 07/11", "下期预告", "第7期_上绳.png"),
    ("gear", 12, "穷孩子玩攀岩", "500 块|够用吗", "便宜的能保命，贵的省力", "穷孩子系列 01", "装备", "穷孩子_01.png"),
]


def demo():
    os.makedirs(OUT, exist_ok=True)
    outs = []
    for key, t, t1, t2, cap, kick, tag, name in DEMO:
        bg = frame_from_video(EP[key], t, os.path.join(TMP, f"{key}_{t}.png"))
        outs.append(make(bg, t1, t2, cap, kick, tag, os.path.join(OUT, name)))

    # 主页 grid 预览（3×2，3:4 卡）
    from PIL import Image as I
    cw, ch, gap = 340, 453, 18
    sheet = I.new("RGB", (cw * 3 + gap * 2, ch * 2 + gap), (18, 18, 18))
    for i, p in enumerate(outs[:6]):
        im = I.open(p).resize((cw, ch))
        x, y = (i % 3) * (cw + gap), (i // 3) * (ch + gap)
        sheet.paste(im, (x, y))
    sheet.save(os.path.join(OUT, "主页grid预览.png"))
    print("  ✅ 主页grid预览.png")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--img"); ap.add_argument("--t1", default=""); ap.add_argument("--t2", default="")
    ap.add_argument("--cap", default=""); ap.add_argument("--kick", default="顶绳季"); ap.add_argument("--tag", default="")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    if a.demo:
        demo(); return
    if not a.img or not a.out:
        ap.error("--img / --out 必填，或用 --demo")
    make(a.img, a.t1, a.t2, a.cap, a.kick, a.tag, a.out)


if __name__ == "__main__":
    main()
