# -*- coding: utf-8 -*-
"""GRIGRI 4 结构标注图：按官方 Nomenclature 图（1-8 编号）重绘中英对照，
编号位置与官方图一一对应，中文用用户提供的说明书部件名。"""
import os
from PIL import Image, ImageDraw, ImageFont

SRC = r"D:\骄峰运营\workspace\grigri\official_nomenclature.png"
OUT_DIR = r"D:\骄峰运营\workspace\grigri"
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"

# 官方图原始坐标（898x1165）
# 编号锚点：与官方图里的 1-8 圈号位置
ANCHORS = {
    1: (790, 283),   # 右侧大片壳板
    2: (245, 300),   # 斜向活动块
    3: (368, 433),   # 圆盘轴心
    4: (545, 466),   # 壳板内侧方块
    5: (455, 573),   # 手柄（下方俯视图）
    6: (330, 770),   # 下侧板
    7: (830, 700),   # 连接孔（下方俯视图右侧圆孔）
    8: (400, 1015),  # 穿戴照片里的制动端绳
}

# 用户提供说明书的中文名（严格按图顺序）
CN = {
    1: "移动侧板",
    2: "凸轮",
    3: "凸轮轴",
    4: "制动块",
    5: "手柄",
    6: "固定侧板",
    7: "连接孔",
    8: "制动端绳索",
}
EN = {
    1: "Moving side plate",
    2: "Cam",
    3: "Cam axle",
    4: "Braking block",
    5: "Handle",
    6: "Fixed side plate",
    7: "Attachment hole",
    8: "Brake-side rope",
}

ACCENT = (255, 199, 44)      # #FFC72C
DARK = (11, 13, 16)          # #0B0D10
GREY = (140, 146, 150)
WHITE = (255, 255, 255)


def load(size, bold=False):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([700 if bold else 400])
    except Exception:
        pass
    return f


def draw_callout(d, box, num, cn, en, font_num, font_cn, font_en,
                 circle_r=22, gap=18, align="left"):
    """在 box（背景条）内画 圈号+中文+英文"""
    x0, y0, x1, y1 = box
    cy = (y0 + y1) // 2
    accent_w = 6
    d.rounded_rectangle(box, radius=14, fill=DARK)
    d.rectangle([x0, y0 + 8, x0 + accent_w, y1 - 8], fill=ACCENT)

    ccx = x0 + accent_w + gap + circle_r
    d.ellipse([ccx - circle_r, cy - circle_r, ccx + circle_r, cy + circle_r], fill=ACCENT)
    tw = d.textlength(str(num), font=font_num)
    d.text((ccx - tw / 2, cy - circle_r + 2), str(num), font=font_num, fill=DARK)

    tx = ccx + circle_r + gap
    d.text((tx, cy - 40), cn, font=font_cn, fill=WHITE)
    d.text((tx, cy + 8), en, font=font_en, fill=GREY)


def main():
    base = Image.open(SRC).convert("RGB")
    W, H = base.size

    # 画布：顶部标题区 + 原图 + 右侧图例 + 底部说明
    scale = 1.0
    img_w, img_h = W, H
    side_w = 430
    head_h = 150
    foot_h = 120
    canvas_w = img_w + side_w
    canvas_h = head_h + img_h + foot_h
    canvas = Image.new("RGB", (canvas_w, canvas_h), (250, 250, 248))
    canvas.paste(base, (0, head_h))

    d = ImageDraw.Draw(canvas)
    f_title = load(46, True)
    f_sub = load(24)
    f_num = load(26, True)
    f_cn = load(30, True)
    f_en = load(20)
    f_foot = load(22)

    # 标题
    d.text((44, 46), "GRIGRI 4 部件名称", font=f_title, fill=DARK)
    d.text((46, 106), "Structure / Nomenclature · 编号与官方图一致", font=f_sub, fill=GREY)

    # 右侧图例：8 条
    legend_x0 = img_w + 24
    box_w = side_w - 48
    top = head_h + 24
    step = (img_h - 60) // 8
    for i, num in enumerate(range(1, 9)):
        by = top + i * step
        draw_callout(d, (legend_x0, by, legend_x0 + box_w, by + step - 14),
                     num, CN[num], EN[num], f_num, f_cn, f_en)

    # 原图上的圈号（与官方位置一致）
    for num, (ax, ay) in ANCHORS.items():
        r = 20
        d.ellipse([ax - r, ay - r, ax + r, ay + r], fill=ACCENT, outline=(255, 255, 255), width=3)
        tw = d.textlength(str(num), font=f_num)
        d.text((ax - tw / 2, ay - 15), str(num), font=f_num, fill=DARK)

    # 底部说明
    fy = head_h + img_h + 34
    d.text((44, fy), "主要材料：铝、不锈钢、尼龙", font=f_foot, fill=DARK)
    d.text((W + 24, fy), "依据：官方说明书 §2 部件名称", font=f_foot, fill=GREY)

    out = os.path.join(OUT_DIR, "GRIGRI4_结构图_中英对照.png")
    canvas.save(out, quality=95)
    print("saved", out, canvas.size)


if __name__ == "__main__":
    main()
