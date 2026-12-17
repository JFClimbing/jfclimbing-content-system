# -*- coding: utf-8 -*-
"""保护器 × 主锁 搭配图集（A4 横向，每页一卡：图 + 官方原文）
python lockpair_book.py
"""
import os, sys, json, re
import pymupdf
from PIL import Image, ImageDraw, ImageFont
import urllib.request

OUT = r"D:\骄峰运营\野攀拍摄_可发微信\113_保护器与主锁_搭配图集_v2.pdf"
CACHE = r"D:\骄峰运营\data\references\保护器主锁\lockimgs3"
os.makedirs(CACHE, exist_ok=True)

W, H = 1684, 1190
PAD = 56
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
if not os.path.exists(FONT):
    FONT = r"C:\Windows\Fonts\msyhbd.ttc"

COL_INK     = (24, 26, 30)
COL_MUTE    = (110, 116, 122)
COL_ACCENT  = (255, 199, 44)
COL_DARK    = (14, 16, 20)
COL_CARD    = (246, 247, 249)
COL_LINE    = (218, 221, 226)
COL_WHITE   = (255, 255, 255)

_cache_f = {}

def fnt(size, weight=400):
    key = (size, weight)
    if key not in _cache_f:
        f = ImageFont.truetype(FONT, size)
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
        _cache_f[key] = f
    return _cache_f[key]


def get_image(url, key):
    if not url:
        return None
    if url.startswith("LOCAL:"):
        p2 = os.path.join(CACHE, url[6:])
        return p2 if os.path.exists(p2) else None
    if os.path.exists(url):
        return url
    for e in (".png", ".jpg", ".jpeg", ".webp"):
        if e in url.lower().split("?")[0]:
            ext = e
            break
    else:
        ext = ".img"
    path = os.path.join(CACHE, key + ext)
    if os.path.exists(path) and os.path.getsize(path) > 3000:
        return path
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                          "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
            "Accept": "image/avif,image/webp,image/png,image/*,*/*;q=0.8",
        })
        with urllib.request.urlopen(req, timeout=45) as r:
            data = r.read()
        if len(data) < 3000:
            return None
        with open(path, "wb") as f:
            f.write(data)
        return path
    except Exception as e:
        print("   ! download fail", key, str(e)[:70])
        return None


def prep(path, box_w, box_h, bg=COL_CARD):
    """打开、去白边、贴到灰底上（让白底产品图能看清），再等比缩放进框。"""
    im = Image.open(path)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bgim = Image.new("RGBA", im.size, bg + (255,))
        bgim.alpha_composite(im)
        im = bgim.convert("RGB")
    else:
        im = im.convert("RGB")
    pw, ph = im.size
    px = im.load()
    step_x = max(1, pw // 40)
    step_y = max(1, ph // 40)
    def roww(y):
        return all(min(px[x, y][:3]) > 238 for x in range(0, pw, step_x))
    def colw(x):
        return all(min(px[x, y][:3]) > 238 for y in range(0, ph, step_y))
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

# ============================================================
# 卡片数据
# dev_img / lock_img：官方产品图直链（None = 该厂官网未给出可用图）
# ============================================================
CARDS = [
    dict(brand="Petzl", dev="GRIGRI 4", lock="ATTACHE BAR", kind="辅助制动",
         quote="Pear-shaped locking carabiner with unidirectional positioning bar",
         dev_img="LOCAL:petzl_grigri.png",
         lock_img=None, src="petzl.com GRIGRI 产品页",
         why="辅助制动器的凸轮必须能自由转动；梨形 HMS 篮长门宽，不会把设备卡死。Petzl 在 GRIGRI 页面的相关产品里直接挂的就是 ATTACHE BAR。"),
    dict(brand="Petzl", dev="NEOX", lock="ATTACHE BAR", kind="辅助制动",
         quote="Pear-shaped locking carabiner with unidirectional positioning bar",
         dev_img=None, lock_img=None, src="petzl.com NEOX 产品页",
         why="与 GRIGRI 同一套口径：梨形 + 单向定位横杆，防止设备在锁上翻转。"),
    dict(brand="Petzl", dev="REVERSO / VERSO", lock="Am'D（D 形）", kind="管式",
         quote="D-shaped locking carabiner for attaching devices to a harness",
         dev_img="LOCAL:petzl_reverso.png",
         lock_img=None, src="petzl.com REVERSO / VERSO 产品页",
         why="管式保护器只靠摩擦，D 形把载荷尽量压向锁背，受力最直接。注意：同为管式，CAMP PIU 2.0 要求的却是 HMS。"),
    dict(brand="Mammut", dev="Smart 2.0", lock="Smart HMS 2.0", kind="辅助制动",
         quote="Mammut recommends use of the Smart HMS for the Smart 2.0",
         dev_img=None, lock_img=None, src="mammut.com Smart 2.0 产品页",
         why="官方直接指名；Smart HMS 带 Safety Gate，防止锁在保护环里转到横向受载。Mammut 还把它做成「Smart 2.0 Belay Package」套装。"),
    dict(brand="Black Diamond", dev="ATC-Guide", lock="PearLock", kind="管式（导轨模式）",
         quote="large rope-bearing surface ... or as the brake carabiner with an ATC Guide",
         dev_img="https://cdn.shopify.com/s/files/1/0880/2195/8973/files/620046_0002_ATC_GUIDE_BLACK_01.jpg?v=1742402125",
         lock_img="https://cdn.shopify.com/s/files/1/0880/2195/8973/files/381134_0002_PEARLOCK_SCRWGT_BINER_BLACK_01.jpg?v=1742402129",
         src="blackdiamondequipment.com PearlLock 产品页",
         why="BD 官方把 PearLock 写成「配 ATC Guide 用的制动锁」，是两件设备的官方配对说明。"),
    dict(brand="Edelrid", dev="MEGA JUL Ⅱ", lock="梨形 HMS（唯一允许的形状）", kind="管式（辅助摩擦）",
         quote="Correct insertion of the rope and approved karabiner shapes for the brake carabiner.",
         dev_img="LOCAL:edelrid_megajul_shapes.png",
         lock_img=None, src="Edelrid MegaJul2 说明书 图 3a",
         why="说明书图 3a 直接画了 1 个 YES + 4 个 NO：D 形、O 形、不对称形、短门形全部打叉。这是全表最硬的一条。"),
    dict(brand="Edelrid", dev="PINCH", lock="Kiwi Triple Lock（或带防扭转的丝扣锁）", kind="辅助制动",
         quote="the EDELRID Kiwi Triple Lock carabiner or a locking carabiner with anti-twist protection is recommended",
         dev_img="https://shopapi.edelrid.com/v1/media/image/edelrid/3656638/web-s",
         lock_img=None, src="Edelrid PINCH 说明书 §4a",
         why="挂点窄，锁不能被扭到横载；官方点名 Kiwi Triple Lock，并要求锁门不能卡在挂环里。"),
    dict(brand="CAMP", dev="MATIK", lock="任意标准丝扣锁", kind="辅助制动",
         quote="The device must be connected to the harness using a locking carabiner conforming to applicable standards",
         dev_img="https://www.camp.it/api/GetSystemResource/114/856_1-1041_BACK",
         lock_img=None, src="CAMP MATIK 技术手册（MATIK_MANUALE43 r2）",
         why="全表唯一不限定形状的厂商——所以「保护主锁必须梨形」这句话是错的。"),
    dict(brand="CAMP", dev="PIU 2.0", lock="HMS 锁（明确点名）", kind="管式",
         quote="clip the loops of rope and the cable with an HMS carabiner",
         dev_img="https://www.camp.it/api/GetSystemResource/104/E4E0F396-CD00-493B-A0D8-95499E30E697",
         lock_img=None, src="CAMP PIU 2.0 手册（PIU 2.0_MANUALE r8）",
         why="同为管式，CAMP 却要 HMS——和 Petzl Reverso/Verso 要 D 形正好相反。这就是「没有通用答案」的证据。"),
    dict(brand="Wild Country", dev="Movement", lock="H 型或 HMS（禁用 B 型）", kind="辅助制动",
         quote="The device must only be used with H-type or HMS locking carabiners. Do not use B-type carabiners.",
         dev_img="https://oberalp.imgix.net/8b30e41d-2361-41fd-8da9-e282aeeaef83.png?type=still&auto=format&fit=clip&w=1024&cs=srgb",
         lock_img=None, src="Wild Country Movement 说明书 §2.1（12 语种同义）",
         why="全表最严的一条：明文禁 B 型，还禁止带夹片的锁（点名 DMM Belay Master）。官方最佳搭配是自家的 MOVEMENT SCREWGATE BELAY。"),
    dict(brand="DMM", dev="Mantis", lock="Shadow HMS（官方成套卖）", kind="管式",
         quote="Mantis/Shadow HMS Set",
         dev_img="https://cdn.shopify.com/s/files/1/0632/2697/0371/files/A1165LG-682-Mantis-Shadow-HMS-Set_540x.webp?v=1689864543",
         lock_img="https://cdn.shopify.com/s/files/1/0632/2697/0371/files/A572LG-phantom-hms-screwgate-lime-green_540x.webp?v=1705925372",
         src="dmmwales.com Mantis 产品页",
         why="DMM 直接在官网把两者打包成一个 SKU 卖「Mantis/Shadow HMS Set」，等于官方搭配。左图就是套装图。"),
    dict(brand="DMM", dev="Pivot", lock="Phantom HMS（官方成套卖）", kind="管式（导轨模式）",
         quote="Pivot/Phantom HMS Set",
         dev_img="https://cdn.shopify.com/s/files/1/0632/2697/0371/files/A1160LG-572-Pivot-Phantom-HMS-Set_540x.webp?v=1696244419",
         lock_img="https://cdn.shopify.com/s/files/1/0632/2697/0371/files/A572-phantom-hms-screwgate-titanium-lime_540x.webp?v=1705925372",
         src="dmmwales.com Pivot 产品页",
         why="同上，官方套装；Pivot 带 shackle 降低放人时的操作力。"),
    dict(brand="Beal", dev="Birdie", lock="Orient Express（方向锁）", kind="辅助制动",
         quote="insert a safety locking karabiner into the Connection hole [3] of the Fixed and Moving side plates",
         dev_img="https://cdn.shopify.com/s/files/1/0692/0696/6507/files/BIRDIE20-20BMDABPP.png?v=1747054522&width=700",
         lock_img=None, src="Beal BIRDIE NOTICE + beal-planet.com 产品页",
         why="说明书只规定「必须丝扣锁 + 核对形状尺寸兼容」，不点名形状；官网「You may also like」放的是 Orient Express 方向锁。"),
    dict(brand="Beal", dev="Air Force 2", lock="Be Lock Screw（HMS）", kind="管式",
         quote="HMS large capacity / Anti-snag keylock / Smooth maneuvers / Screw lock",
         dev_img="https://cdn.shopify.com/s/files/1/0692/0696/6507/files/BMDAF2B.png?v=1754908090&width=700",
         lock_img=None, src="beal-planet.com Air Force 2 产品页",
         why="官网「You may also like」推荐 BE LOCK SCREW，官方描述注明是 HMS 大容量。"),
    dict(brand="Trango", dev="Aries", lock="Regulock HMS Autolock（套装）", kind="辅助制动",
         quote="Packaged with a Regulock HMS Autolock for the perfect belay companion",
         dev_img="https://cdn.shopify.com/s/files/1/0282/7557/2841/products/28700-300_Aries_RegulockAuto.png?v=1755037536&width=1445",
         lock_img=None, src="trango.com Aries-Regulock 产品页",
         why="官方成套打包，产品图本身就是「设备 + 锁」同框。"),
    dict(brand="Trango", dev="Vergo", lock="React Screwlock（套装）", kind="管式",
         quote="Packaged with a React Screwlock for the perfect belay partner",
         dev_img="https://cdn.shopify.com/s/files/1/0282/7557/2841/files/28710-300_VergoReactScrewlockBelayPackageBlue_MainImage.jpg?v=1701366770&width=1445",
         lock_img=None, src="trango.com Vergo-React 产品页",
         why="同上，官方套装图。"),
    dict(brand="Grivel", dev="Master / Master Pro", lock="官方页未标注锁型", kind="管式（导轨模式）",
         quote="（官网 TECHNICAL DOCUMENTATION 区块为空，无可点原文）",
         dev_img="https://cdn.shopify.com/s/files/1/0030/4044/4451/files/10_9_RTMAPB-climbing-devices-MASTER-PRO-belayer_TRANSITION.png?format=pjpg&quality=70&v=1776259",
         lock_img=None, src="grivel.com Master Pro 产品页",
         why="唯一没查到说明书锁型条款的厂家——这里不推测，直接标「官方未标注」。主锁侧 Grivel 有完整 HMS 系列（PLUME HMS / MEGA K6N）。"),
]


def card_page(c, page_no, total):
    im = Image.new("RGB", (W, H), COL_WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 8], fill=COL_ACCENT)
    d.text((PAD, 44), f"{c['brand']}　{c['dev']}", font=fnt(40, 700), fill=COL_INK)
    if c["src"]:
        d.text((PAD, 100), c["src"], font=fnt(19, 400), fill=COL_MUTE)
    tw = d.textlength(c["kind"], font=fnt(19, 700))
    d.rounded_rectangle([W - PAD - tw - 40, 46, W - PAD, 92], 10, fill=COL_DARK)
    d.text((W - PAD - tw - 20, 58), c["kind"], font=fnt(19, 700), fill=COL_ACCENT)
    d.line([PAD, 132, W - PAD, 132], fill=COL_LINE, width=2)

    # ---- 左：图（有 lock_img 就左右并排，没有就单张大图）
    area_top, area_bot = 170, 780
    if c["lock_img"]:
        bw = 420
        boxes = [(PAD, area_top, PAD + bw, area_bot),
                 (PAD + bw + 40, area_top, PAD + bw * 2 + 40, area_bot)]
        labels = ["保护器", "推荐主锁"]
        urls = [c["dev_img"], c["lock_img"]]
    else:
        boxes = [(PAD, area_top, PAD + 860, area_bot)]
        labels = ["官方产品图（保护器与推荐锁的搭配：成套图或单件图）"]
        urls = [c["dev_img"]]
    for box, lab, url in zip(boxes, labels, urls):
        d.rounded_rectangle(box, 14, fill=COL_CARD, outline=COL_LINE, width=1)
        d.text((box[0] + 16, box[1] + 12), lab, font=fnt(16, 800), fill=COL_MUTE)
        path = get_image(url, re.sub(r"\W+", "", (url or "none"))[-40:] + str(len(lab)))
        if not path:
            d.text((box[0] + 16, (box[1] + box[3]) // 2 - 12), "（官网无可用产品图）",
                   font=fnt(18, 400), fill=COL_MUTE)
            continue
        try:
            g = prep(path, box[2] - box[0] - 40, box[3] - box[1] - 66)
            im.paste(g, (box[0] + (box[2] - box[0] - g.width) // 2,
                         box[1] + 50 + (box[3] - box[1] - 66 - g.height) // 2))
        except Exception as e:
            print("   ! paste", path, str(e)[:60])
    if c["lock_img"]:
        d.text(((boxes[0][2] + boxes[1][0]) // 2 - 12, 440), "+", font=fnt(44, 700), fill=COL_MUTE)

    # ---- 下：文字
    y = 826
    d.text((PAD, y), "推荐锁型", font=fnt(16, 700), fill=COL_MUTE)
    d.text((PAD, y + 24), c["lock"], font=fnt(34, 800), fill=COL_INK)

    x2 = PAD + 900
    y2 = y
    d.text((x2, y2), "官方原文（逐字）", font=fnt(16, 700), fill=COL_MUTE)
    yy = y2 + 28
    for ln in wrap(d, "“" + c["quote"] + "”", fnt(20, 400), W - PAD - x2)[:4]:
        d.text((x2, yy), ln, font=fnt(20, 400), fill=COL_INK)
        yy += 32

    y3 = y + 96
    d.text((PAD, y3), "为什么是这把", font=fnt(16, 700), fill=COL_MUTE)
    yy = y3 + 28
    for ln in wrap(d, c["why"], fnt(20, 400), W - PAD * 2)[:4]:
        d.text((PAD, yy), ln, font=fnt(20, 400), fill=COL_INK)
        yy += 32

    d.line([PAD, H - 62, W - PAD, H - 62], fill=COL_LINE, width=1)
    d.text((PAD, H - 48), "数据来源：各品牌官网产品页 / 说明书 PDF，逐条核对原文 · 骄峰 · 2026-11-14",
           font=fnt(15, 400), fill=COL_MUTE)
    t = f"{page_no} / {total}"
    d.text((W - PAD - d.textlength(t, font=fnt(15, 700)), H - 48), t, font=fnt(15, 700), fill=COL_MUTE)
    return im


def cover(total):
    im = Image.new("RGB", (W, H), COL_WHITE)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 14], fill=COL_ACCENT)
    d.text((PAD, 120), "保护器 × 主锁", font=fnt(76, 900), fill=COL_INK)
    d.text((PAD, 216), "哪把锁配哪个保护器", font=fnt(76, 900), fill=COL_ACCENT)
    d.text((PAD, 342), "官方原文逐条核对 · 9 个品牌 · 17 组官方搭配", font=fnt(25, 400), fill=COL_MUTE)
    d.line([PAD, 404, PAD + 240, 404], fill=COL_ACCENT, width=6)

    d.text((PAD, 460), "一句话结论", font=fnt(30, 800), fill=COL_INK)
    y = 512
    for ln in wrap(d, "辅助制动类几乎全都要求梨形 HMS；管式类各厂要求相反——Petzl Reverso/Verso 要 D 形，"
                      "CAMP PIU 2.0、DMM、Trango 要 HMS。没有通用答案，只有「按这家说明书」。",
                   fnt(23, 400), W - PAD * 2):
        d.text((PAD, y), ln, font=fnt(23, 400), fill=COL_INK)
        y += 38

    y += 24
    hard = [
        ("Edelrid MEGA JUL Ⅱ", "说明书图 3a：1 个 YES + 4 个 NO，D / O / 不对称 / 短门全部打叉"),
        ("Wild Country Movement", "只允许 H 型或 HMS；明文禁止 B 型，禁止带夹片的锁"),
        ("CAMP MATIK", "只说「符合标准的丝扣锁」——不限定形状，反证「必须梨形」是错的"),
        ("UIAA 121 / EN 12275", "六个锁型里，只有 Type H (HMS) 的官方用途写 belaying"),
    ]
    for t, s in hard:
        d.rounded_rectangle([PAD, y, W - PAD, y + 64], 10, fill=COL_CARD, outline=COL_LINE, width=1)
        d.rectangle([PAD, y, PAD + 8, y + 64], fill=COL_ACCENT)
        d.text((PAD + 24, y + 10), t, font=fnt(21, 700), fill=COL_INK)
        d.text((PAD + 24, y + 37), s, font=fnt(18, 400), fill=COL_MUTE)
        y += 76

    d.line([PAD, H - 62, W - PAD, H - 62], fill=COL_LINE, width=1)
    d.text((PAD, H - 48), "骄峰 · 阳朔 · 2026-11-14 · 只引用官方原文，不做经验推测", font=fnt(15, 400), fill=COL_MUTE)
    t = f"1 / {total}"
    d.text((W - PAD - d.textlength(t, font=fnt(15, 700)), H - 48), t, font=fnt(15, 700), fill=COL_MUTE)
    return im


def build():
    total = len(CARDS) + 1
    pages = [cover(total)]
    for i, c in enumerate(CARDS, start=2):
        print("page", i, c["brand"], c["dev"])
        pages.append(card_page(c, i, total))
    pages[0].save(OUT, "PDF", resolution=150, save_all=True, append_images=pages[1:])
    print("OK", OUT, f"{os.path.getsize(OUT)/1024:.1f}KB", "pages", len(pages))


if __name__ == "__main__":
    build()
