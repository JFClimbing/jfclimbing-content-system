# -*- coding: utf-8 -*-
"""GRIGRI 4 结构图（原创绘制版）——完全重画，不贴官方图。
形状按原理示意：上侧板 / 下侧板 / 凸轮 / 凸轮轴 / 制动块 / 手柄 / 连接孔 / 制动端绳索。
"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = r"D:\骄峰运营\workspace\grigri"
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"

W, H = 1400, 1800
BG = (16, 18, 22)
PANEL = (24, 27, 33)
ACCENT = (255, 199, 44)
WHITE = (247, 248, 250)
GREY = (150, 157, 165)
LINE = (70, 76, 86)
STEEL = (206, 210, 216)
STEEL_D = (168, 174, 182)
STEEL_L = (236, 239, 243)
ORANGE = (232, 98, 42)
ROPE = (122, 200, 150)


def load(size, bold=False):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([700 if bold else 400])
    except Exception:
        pass
    return f


def rrect_shadow(base, box, radius, fill, shadow=14, alpha=90):
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle([box[0], box[1] + 6, box[2], box[3] + 6], radius=radius, fill=(0, 0, 0, alpha))
    lay = lay.filter(ImageFilter.GaussianBlur(shadow))
    base.alpha_composite(lay)
    d2 = ImageDraw.Draw(base)
    d2.rounded_rectangle(box, radius=radius, fill=fill)


def draw_plate_up(d, cx, cy):
    """上侧板：右侧那片大的，带三个减轻孔"""
    body = [
        (cx - 250, cy + 40), (cx - 150, cy - 130), (cx - 10, cy - 200),
        (cx + 130, cy - 175), (cx + 205, cy - 60), (cx + 175, cy + 60),
        (cx + 40, cy + 130), (cx - 110, cy + 140), (cx - 230, cy + 110),
    ]
    d.polygon(body, fill=STEEL, outline=LINE)
    # 侧面厚度
    d.line(body + [body[0]], fill=LINE, width=3, joint="curve")
    # 减轻孔
    for (dx, dy, rx, ry) in [(-30, -95, 60, 46), (78, -78, 40, 34), (60, 30, 34, 40), (-150, 5, 30, 30)]:
        d.ellipse([cx + dx - rx, cy + dy - ry, cx + dx + rx, cy + dy + ry],
                  fill=PANEL, outline=STEEL_D, width=3)
    # 高光
    d.line([(cx - 150, cy - 120), (cx - 20, cy - 182)], fill=STEEL_L, width=4)


def draw_plate_down(d, cx, cy):
    """下侧板：左侧那片，带凸轮窗口"""
    body = [
        (cx - 260, cy + 10), (cx - 190, cy - 110), (cx - 60, cy - 165),
        (cx + 90, cy - 150), (cx + 175, cy - 60), (cx + 160, cy + 70),
        (cx + 40, cy + 150), (cx - 120, cy + 165), (cx - 235, cy + 110),
    ]
    d.polygon(body, fill=STEEL_D, outline=LINE)
    d.line(body + [body[0]], fill=LINE, width=3, joint="curve")
    d.line([(cx - 190, cy - 100), (cx - 60, cy - 152)], fill=STEEL_L, width=4)


def draw_cam(d, cx, cy, angle=0):
    """凸轮：偏心水滴形，中间轴"""
    pts = []
    n = 90
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 78 + 26 * math.cos(t) + 8 * math.cos(2 * t)
        a = t + math.radians(angle)
        pts.append((cx + r * math.cos(a) * 1.15, cy + r * math.sin(a) * 0.92))
    d.polygon(pts, fill=STEEL, outline=(60, 66, 76))
    d.line(pts + [pts[0]], fill=(50, 56, 66), width=4, joint="curve")
    # 制动齿纹（外缘几道）
    for i in range(5):
        a0 = math.radians(20 + i * 14)
        a1 = a0 + math.radians(8)
        r0, r1 = 96, 112
        d.line([(cx + r0 * math.cos(a0), cy + r0 * math.sin(a0) * 0.92),
                (cx + r1 * math.cos(a1) * 1.12, cy + r1 * math.sin(a1) * 0.9)],
               fill=(120, 126, 136), width=5)
    # 轴
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(58, 64, 74), outline=(120, 130, 142), width=3)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(96, 104, 116))


def draw_handle(d, cx, cy):
    """手柄：橙色扳手，左下伸出"""
    pts = [(cx, cy), (cx - 60, cy + 70), (cx - 120, cy + 150),
           (cx - 100, cy + 178), (cx - 60, cy + 168), (cx - 10, cy + 92), (cx + 18, cy + 40)]
    d.polygon(pts, fill=ORANGE, outline=(150, 60, 24))
    d.line(pts + [pts[0]], fill=(150, 60, 24), width=4, joint="curve")
    d.line([(cx - 30, cy + 40), (cx - 92, cy + 148)], fill=(255, 150, 100), width=4)


def draw_ropes(d, top, bottom, cam_cx, cam_cy):
    """两根绳：攀爬端（左上进）与制动端（右下出）"""
    # 攀登端
    d.line([(top[0], top[1]), (cam_cx - 70, cam_cy - 120), (cam_cx - 40, cam_cy - 30)],
           fill=ROPE, width=14, joint="curve")
    # 绕过凸轮
    d.arc([cam_cx - 96, cam_cy - 96, cam_cx + 96, cam_cy + 96], 200, 340, fill=ROPE, width=14)
    # 制动端
    d.line([(cam_cx + 30, cam_cy + 40), (bottom[0] - 60, (cam_cy + bottom[1]) / 2 + 40), (bottom[0], bottom[1])],
           fill=ROPE, width=14, joint="curve")


def badge(d, x, y, num, r=21, font=None):
    d.ellipse([x - r, y - r, x + r, y + r], fill=ACCENT)
    tw = d.textlength(str(num), font=font)
    d.text((x - tw / 2, y - r + 1), str(num), font=font, fill=(16, 18, 22))


def main():
    base = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(base)

    f_h1 = load(58, True)
    f_h2 = load(24)
    f_cn = load(34, True)
    f_en = load(19)
    f_num = load(24, True)
    f_note = load(21)

    # 顶部标题
    d.text((70, 62), "GRIGRI 4", font=f_h1, fill=ACCENT)
    d.text((70, 136), "结构不是黑箱：8 个部件，各自干什么", font=f_h2, fill=GREY)

    # ---- 主图区 ----
    panel = (60, 210, W - 60, 1180)
    rrect_shadow(base, panel, 34, PANEL + (255,))
    d = ImageDraw.Draw(base)

    cx, cy = 470, 690
    draw_plate_up(base if False else d, cx + 130, cy - 40)
    draw_plate_down(d, cx - 40, cy + 60)
    draw_cam(d, cx + 10, cy + 20, angle=-18)
    draw_handle(d, cx - 10, cy + 60)
    draw_ropes(d, (cx - 330, cy - 300), (cx + 330, cy + 380), cx + 10, cy + 20)

    # 圈号（位置对应部件）
    badge(d, cx + 300, cy - 190, 1, font=f_num)   # 上/移动侧板
    badge(d, cx + 78, cy + 6, 2, font=f_num)      # 凸轮
    badge(d, cx + 10, cy + 20, 3, font=f_num)     # 凸轮轴（叠在轴上，稍偏）
    badge(d, cx + 128, cy + 96, 4, font=f_num)    # 制动块（凸轮下缘）
    badge(d, cx - 96, cy + 168, 5, font=f_num)    # 手柄
    badge(d, cx - 250, cy + 120, 6, font=f_num)   # 下/固定侧板
    badge(d, cx - 210, cy - 90, 7, font=f_num)    # 连接孔
    badge(d, cx + 300, cy + 250, 8, font=f_num)   # 制动端绳索

    # 右侧标注线 + 文字（在面板内右侧留白）
    items = [
        (1, "移动侧板", "Moving side plate", (cx + 300, cy - 190)),
        (2, "凸轮", "Cam", (cx + 78, cy + 6)),
        (3, "凸轮轴", "Cam axle", (cx + 10, cy + 20)),
        (4, "制动块", "Braking block", (cx + 128, cy + 96)),
        (5, "手柄", "Handle", (cx - 96, cy + 168)),
        (6, "固定侧板", "Fixed side plate", (cx - 250, cy + 120)),
        (7, "连接孔", "Attachment hole", (cx - 210, cy - 90)),
        (8, "制动端绳索", "Brake-side rope", (cx + 300, cy + 250)),
    ]

    # 左下说明
    d.text((110, 1120), "编号与官方说明书 §2 一致 · 图示为原理示意，非实物比例", font=f_note, fill=GREY)

    # ---- 底部 8 条图例：2 列 × 4 行 ----
    card_top = 1220
    col_w = (W - 140 - 40) // 2
    row_h = 120
    for i, (num, cn, en, _) in enumerate(items):
        col = i % 2
        row = i // 2
        x0 = 70 + col * (col_w + 40)
        y0 = card_top + row * (row_h + 16)
        box = (x0, y0, x0 + col_w, y0 + row_h)
        rrect_shadow(base, box, 20, (30, 34, 41, 255), shadow=10, alpha=70)
        d = ImageDraw.Draw(base)
        d.rectangle([x0, y0 + 22, x0 + 6, y0 + row_h - 22], fill=ACCENT)
        badge(d, x0 + 58, y0 + row_h // 2, num, r=24, font=f_num)
        d.text((x0 + 100, y0 + 26), cn, font=f_cn, fill=WHITE)
        d.text((x0 + 100, y0 + 74), en, font=f_en, fill=GREY)

    # 材料
    d.text((70, H - 74), "主要材料：铝 · 不锈钢 · 尼龙", font=f_note, fill=ACCENT)
    d.text((W - 470, H - 74), "依据：官方说明书 §2 部件名称", font=f_note, fill=GREY)

    out = os.path.join(OUT, "GRIGRI4_结构图_重绘版.png")
    base.convert("RGB").save(out, quality=95)
    print("saved", out, base.size)


if __name__ == "__main__":
    main()
