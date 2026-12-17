# -*- coding: utf-8 -*-
"""6 张卡的 PDF：龟龟4代 / Petzl REVERSO / 索乐克 ATC / Edelrid PINCH / DMM Pivot / Mammut Smart 2.0
版式：A4 横向一页一卡
  左：保护器照片 | 中：推荐主锁照片 | 右：推荐锁型 + 官方原文 + 为什么是这把 + 来源
"""
import os
from PIL import Image, ImageDraw, ImageFont

FONT_R = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
CACHE = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
OUT = r"D:\骄峰运营\野攀拍摄_可发微信\114_六款保护器配锁图卡_2026-11-14.pdf"

W, H = 1684, 1190
PAD = 64
WHITE = (255, 255, 255)
INK = (23, 25, 31)
MUTE = (110, 116, 124)
LINE = (226, 229, 234)
CARD = (247, 248, 250)
ACCENT = (255, 175, 20)
DARK = (18, 20, 24)


def fnt(size, weight=400):
    f = ImageFont.truetype(FONT_R, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def wrap(d, text, font, max_w):
    lines, cur = [], ""
    for ch in text:
        if ch == "\n":
            lines.append(cur); cur = ""; continue
        if d.textlength(cur + ch, font=font) <= max_w:
            cur += ch
        else:
            lines.append(cur); cur = ch
    if cur:
        lines.append(cur)
    return lines


def prep(path, box_w, box_h, thr=238):
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg.convert("RGB")
    else:
        im = im.convert("RGB")
    pw, ph = im.size
    px = im.load()
    sx = max(1, pw // 40); sy = max(1, ph // 40)

    def roww(y):
        return all(min(px[x, y][:3]) > thr for x in range(0, pw, sx))

    def colw(x):
        return all(min(px[x, y][:3]) > thr for y in range(0, ph, sy))

    t = 0
    while t < ph - 1 and roww(t):
        t += 1
    b = ph - 1
    while b > t and roww(b):
        b -= 1
    l = 0
    while l < pw - 1 and colw(l):
        l += 1
    r = pw - 1
    while r > l and colw(r):
        r -= 1
    if r - l > 60 and b - t > 60:
        im = im.crop((l, t, r + 1, b + 1))
    k = min(box_w / im.width, box_h / im.height)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)


CARDS = [
    dict(
        brand="Petzl", dev="GRIGRI 4（龟龟 4 代）", kind="辅助制动",
        dev_img="petzl_grigri4_dev.png", lock_name="ATTACHE BAR",
        lock_img="petzl_attache_bar_lock.png",
        quote="Pear-shaped locking carabiner with unidirectional positioning bar",
        quote_cn="梨形丝扣锁，带单向定位横杆。",
        why=[
            "凸轮式保护器挂在锁上会晃动，GRIGRI 说明书要求「凸轮和外壳必须随时能自由转动」；",
            "锁太小或太方（D 形）会卡住凸轮，导致收绳后设备回不了位。",
            "梨形（HMS）篮部更长更宽，横杆把设备固定在锁背一侧，设备不会翻到锁门这一侧——",
            "Petzl 锁门侧受载只有主轴强度的 30%（WILLIAM 7 kN / 27 kN）。",
        ],
        src=[
            "产品页：petzl.com › Sport › GRIGRI（相关产品直接挂 ATTACHE BAR）",
            "原文：GRIGRI/ATTACHE BAR 产品描述 “Pear-shaped locking carabiner with",
            "unidirectional positioning bar”",
            "受力：petzl.com 技术文档 carabiner-dangerous-loading（锁门侧仅 30%）",
        ],
    ),
    dict(
        brand="Petzl", dev="REVERSO", kind="管式",
        dev_img="petzl_reverso.png", lock_name="Am'D（D 形）",
        lock_img="petzl_amd_lock.png",
        quote="D-shaped locking carabiner for attaching devices to a harness",
        quote_cn="D 形丝扣锁，用于把设备连接到安全带。",
        why=[
            "REVERSO 是纯摩擦管式保护器，没有凸轮，不存在「卡住凸轮」的问题；",
            "D 形锁把受力尽量压向锁背（DMM 力学说明），主轴强度利用率最高、最不容易被拧到横载。",
            "注意：同为管式，CAMP PIU 2.0 要求的却是 HMS——管式不能一概而论，要按各厂说明书。",
        ],
        src=[
            "产品页：petzl.com › Sport › REVERSO / VERSO",
            "原文：“D-shaped locking carabiner for attaching devices to a harness”",
            "锁型：EN 12275 / UIAA 121 Type T（directional）",
        ],
    ),
    dict(
        brand="Black Diamond（索乐克）", dev="ATC-Guide", kind="管式 / 导轨模式",
        dev_img="bd_atcguide_dev.png", lock_name="PearLock（HMS）",
        lock_img="bd_pearlock_lock.png",
        quote="large rope-bearing surface … or as the brake carabiner with an ATC Guide",
        quote_cn="大绳面接触面……或作为配 ATC Guide 使用的制动锁。",
        why=[
            "BD 说明书里，PearLock 的定位之一就是「配 ATC-Guide 用的制动锁」——厂商自己给的配对；",
            "导轨模式下要解卡、要用细锁孔，梨形的大篮部让绳和锁都能顺畅通过；",
            "ATC-Guide 的细孔（guide mode 孔）需要加锁才安全，PearLock 丝扣门正好。",
        ],
        src=[
            "产品页：blackdiamondequipment.com › PearLock Screwgate",
            "原文：“large rope-bearing surface … or as the brake carabiner with an ATC Guide”",
            "同页：ATC-Guide“guide mode lets you belay one or two seconding climbers off an anchor”",
        ],
    ),
    dict(
        brand="Edelrid（安多瑞）", dev="PINCH", kind="辅助制动",
        dev_img="edelrid_pinch_dev.png", lock_name="Kiwi Triple Lock（或带防扭转的丝扣锁）",
        lock_img=None,
        quote="the EDELRID Kiwi Triple Lock carabiner or a locking carabiner with anti-twist protection is recommended",
        quote_cn="推荐使用 EDELRID Kiwi Triple Lock 主锁，或任何带防扭转保护功能的丝扣锁。",
        why=[
            "PINCH 的挂点很窄（说明书要求挂环宽度 min 10 mm / 织物 20 mm / 金属 17 mm）；",
            "锁一旦在挂环里横过来，载荷就落到次轴甚至锁门侧。说明书原文：",
            "“It must be ensured that the carabiner lock cannot jam in the mounting eyelets.”",
            "——所以官方点名 Kiwi Triple Lock（三动锁门，不容易被挤开）或任何带 anti-twist 的锁。",
        ],
        src=[
            "说明书：Edelrid PINCH GAL PDF（avs.edelrid.com），§4a 挂装章节",
            "原文见上方引号内英文（逐字）",
        ],
    ),
    dict(
        brand="DMM", dev="Pivot", kind="管式 / 导轨模式",
        dev_img="dmm_pivot_set.png", lock_name="Phantom HMS（官方成套卖）",
        lock_img="dmm_phantomhms_lock.png",
        quote="Pivot/Phantom HMS Set",
        quote_cn="Pivot / Phantom HMS 套装（官网直接作为一个 SKU 售卖）。",
        why=[
            "DMM 官网把「Pivot + Phantom HMS」打包成一个商品卖——等于官方搭配，不用猜；",
            "Pivot 带 shackle（卸扣），放人下降时操作力更小；管式导轨模式需要梨形大篮；",
            "DMM 另有 Belay Master 的夹片锁，但 Wild Country Movement 说明书明确禁用夹片锁，",
            "所以这里推荐不带夹片的 Phantom HMS，兼容面最广。",
        ],
        src=[
            "产品页：dmmwales.com › Belay & Descent › Pivot & Phantom HMS Set",
            "原文：“Pivot/Phantom HMS Set”（套装名即官方搭配）",
        ],
    ),
    dict(
        brand="Mammut（猛犸象）", dev="Smart 2.0", kind="辅助制动",
        dev_img="mammut_smart_dev.png", lock_name="Smart HMS 2.0（官方指名）",
        lock_img=None,
        quote="Mammut recommends use of the Smart HMS for the Smart 2.0",
        quote_cn="Mammut 建议 Smart 2.0 搭配使用 Smart HMS。",
        why=[
            "官方不只「推荐」，还直接把两者做成套装「Smart 2.0 Belay Package」；",
            "Smart HMS 带 Safety Gate（防横载挡片），原文：",
            "“the Safety Gate prevents the Smart HMS from twisting in the belay loop”；",
            "——管式辅助制动最怕锁在保护环里被拧成横载，这个挡片就是为此设计的。",
        ],
        src=[
            "产品页：mammut.com › Climbing Equipment › Smart 2.0",
            "原文：“Mammut recommends use of the Smart HMS for the Smart 2.0”",
            "套装页：Smart 2.0 Belay Package（Safety Gate 原句）",
        ],
    ),
]


def card(c, page_no, total):
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.text((PAD, 40), f"{c['brand']}　{c['dev']}", font=fnt(40, 700), fill=INK)
    tw = d.textlength(c["kind"], font=fnt(19, 700))
    d.rounded_rectangle([W - PAD - tw - 40, 42, W - PAD, 88], 10, fill=DARK)
    d.text((W - PAD - tw - 20, 54), c["kind"], font=fnt(19, 700), fill=ACCENT)
    d.line([PAD, 128, W - PAD, 128], fill=LINE, width=2)

    # ---- 两张图
    top, bot = 160, 700
    bw = 400
    boxes = [(PAD, top, PAD + bw, bot), (PAD + bw + 56, top, PAD + bw * 2 + 56, bot)]
    labels = ["保护器", f"推荐主锁：{c['lock_name']}"]
    names = [c["dev_img"], c["lock_img"]]
    for box, lab, nm in zip(boxes, labels, names):
        d.rounded_rectangle(box, 14, fill=CARD, outline=LINE, width=1)
        d.text((box[0] + 16, box[1] + 12), lab, font=fnt(16, 700), fill=MUTE)
        if not nm:
            msg = "（官网未单独出图）\n本页下方给出官方出处"
            for i, ln in enumerate(msg.split("\n")):
                d.text((box[0] + 24, (box[1] + box[3]) // 2 - 10 + i * 34),
                       ln, font=fnt(18, 400), fill=MUTE)
            continue
        p = os.path.join(CACHE, nm)
        if not os.path.exists(p):
            d.text((box[0] + 24, (box[1] + box[3]) // 2), "（缺图）", font=fnt(18, 400), fill=MUTE)
            continue
        g = prep(p, box[2] - box[0] - 48, box[3] - box[1] - 70)
        im.paste(g, (box[0] + (box[2] - box[0] - g.width) // 2,
                     box[1] + 46 + (box[3] - box[1] - 70 - g.height) // 2))
    d.text(((boxes[0][2] + boxes[1][0]) // 2 - 12, 400), "+", font=fnt(46, 700), fill=MUTE)

    # ---- 右侧文字
    x = PAD + bw * 2 + 120
    mw = W - PAD - x
    y = 168
    d.text((x, y), "推荐锁型", font=fnt(16, 700), fill=MUTE)
    y += 26
    for ln in wrap(d, c["lock_name"], fnt(30, 800), mw)[:2]:
        d.text((x, y), ln, font=fnt(30, 800), fill=INK)
        y += 40

    y += 10
    d.text((x, y), "官方原文（逐字）", font=fnt(16, 700), fill=MUTE)
    y += 26
    for ln in wrap(d, "“" + c["quote"] + "”", fnt(18, 400), mw)[:4]:
        d.text((x, y), ln, font=fnt(18, 400), fill=(60, 66, 74))
        y += 27
    for ln in wrap(d, "译：" + c["quote_cn"], fnt(17, 400), mw)[:2]:
        d.text((x, y), ln, font=fnt(17, 400), fill=MUTE)
        y += 26

    y += 8
    d.text((x, y), "为什么是这把", font=fnt(16, 700), fill=MUTE)
    y += 26
    for ln in wrap(d, "".join(c["why"]), fnt(18, 400), mw):
        if y > bot - 24:
            break
        d.text((x, y), ln, font=fnt(18, 400), fill=INK)
        y += 28

    # ---- 来源
    ly = bot + 26
    d.line([PAD, ly, W - PAD, ly], fill=LINE, width=1)
    ly += 14
    d.text((PAD, ly), "来源（可逐条核对）", font=fnt(16, 700), fill=MUTE)
    ly += 26
    for ln in c["src"]:
        d.text((PAD, ly), "· " + ln, font=fnt(16, 400), fill=(60, 66, 74))
        ly += 24

    d.line([PAD, H - 56, W - PAD, H - 56], fill=LINE, width=1)
    d.text((PAD, H - 44), "骄峰 · 阳朔 · 2026-11-14 · 只引用厂商官网 / 说明书原文，不做经验推测",
           font=fnt(14, 400), fill=MUTE)
    t = f"{page_no} / {total}"
    d.text((W - PAD - d.textlength(t, font=fnt(14, 700)), H - 44), t,
           font=fnt(14, 700), fill=MUTE)
    return im


def cover(total):
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=ACCENT)
    d.text((PAD, 130), "六款保护器，配什么主锁", font=fnt(66, 900), fill=INK)
    d.text((PAD, 220), "龟龟 4 代 / REVERSO / ATC / PINCH / Pivot / Smart 2.0",
           font=fnt(30, 700), fill=ACCENT)
    d.text((PAD, 290), "每家厂商自己的说明书说了算 —— 一页一组，左保护器、右主锁", font=fnt(22, 400), fill=MUTE)
    d.line([PAD, 350, PAD + 220, 350], fill=ACCENT, width=6)

    y = 400
    rows = [
        ("Petzl GRIGRI 4（龟龟 4 代）", "ATTACHE BAR", "梨形 + 单向定位横杆，锁住凸轮不让它卡"),
        ("Petzl REVERSO", "Am'D（D 形）", "纯摩擦无凸轮，D 形把力压向锁背"),
        ("Black Diamond ATC-Guide（索乐克）", "PearLock（HMS）", "官方写明「配 ATC Guide 作制动锁」"),
        ("Edelrid PINCH（安多瑞）", "Kiwi Triple Lock", "挂点窄，必须防扭转"),
        ("DMM Pivot", "Phantom HMS", "官网直接打包卖「Pivot/Phantom HMS Set」"),
        ("Mammut Smart 2.0（猛犸象）", "Smart HMS 2.0", "官方指名 + 做成套装，带 Safety Gate"),
    ]
    for name, lock, why in rows:
        d.rounded_rectangle([PAD, y, W - PAD, y + 88], 12, fill=CARD, outline=LINE, width=1)
        d.rectangle([PAD, y, PAD + 8, y + 88], fill=ACCENT)
        d.text((PAD + 28, y + 12), name, font=fnt(24, 700), fill=INK)
        d.text((PAD + 28, y + 48), why, font=fnt(17, 400), fill=MUTE)
        lw = d.textlength(lock, font=fnt(24, 800))
        d.text((W - PAD - 28 - lw, y + 30), lock, font=fnt(24, 800), fill=(196, 132, 12))
        y += 100

    d.line([PAD, H - 56, W - PAD, H - 56], fill=LINE, width=1)
    d.text((PAD, H - 44), "骄峰 · 阳朔 · 2026-11-14 · 数据来源：各厂官网产品页 / 说明书 PDF",
           font=fnt(14, 400), fill=MUTE)
    t = f"1 / {total}"
    d.text((W - PAD - d.textlength(t, font=fnt(14, 700)), H - 44), t,
           font=fnt(14, 700), fill=MUTE)
    return im


pages = [cover(len(CARDS) + 1)]
for i, c in enumerate(CARDS):
    pg = card(c, i + 2, len(CARDS) + 1)
    pages.append(pg)
    print("ok", i + 2, c["brand"], c["dev"])

pages[0].save(OUT, "PDF", resolution=150, save_all=True, append_images=pages[1:])
print("PDF ->", OUT, os.path.getsize(OUT) // 1024, "KB")
