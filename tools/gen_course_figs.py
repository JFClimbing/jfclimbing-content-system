# -*- coding: utf-8 -*-
"""顶绳课程 图文版 配图生成器 — 21 张清晰示意线稿."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1400, 1000
INK   = (32, 42, 64)     # 主线墨色
RED   = (198, 44, 44)    # 受力/危险
BLUE  = (40, 92, 182)    # 制动端
GRN   = (46, 138, 76)    # 正确
GREY  = (128, 138, 154)  # 辅助
LGREY = (232, 235, 240)
FONT  = "C:/Windows/Fonts/NotoSansSC-VF.ttf"
OUT   = r"D:\骄峰运营\workspace\顶绳课程_图文版\figs"
os.makedirs(OUT, exist_ok=True)

def F(sz): return ImageFont.truetype(FONT, sz)

def fig():
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    return im, d

def title(d, s, sub=""):
    d.text((56, 44), s, font=F(60), fill=INK)
    if sub:
        d.text((56, 124), sub, font=F(30), fill=GREY)

def label(d, xy, s, color=INK, size=28, anchor_center=True):
    d.text(xy, s, font=F(size), fill=color, anchor="mm" if anchor_center else "la")

def seg(d, pts, w, color, joint="curve"):
    d.line(pts, fill=color, width=w, joint=joint)

def rope(d, pts, w=24, color=INK):
    """画一段绳(折线圆角 + 圆端帽)，pts 为 (x,y) 序列."""
    seg(d, pts, w, color)
    for x, y in (pts[0], pts[-1]):
        d.ellipse([x-w/2, y-w/2, x+w/2, y+w/2], fill=color)

def over(d, pts, w=24, color=INK):
    """画在绳结上方的绳股，先白描边再填色，形成压结间隙."""
    seg(d, pts, w+10, "white")
    rope(d, pts, w, color)

def circle(d, cx, cy, r, color=INK, width=6, fill=None):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=color, width=width, fill=fill)

def line(d, a, b, color=INK, width=6):
    d.line([a, b], fill=color, width=width)

def arrow(d, a, b, color=INK, width=5, head=16):
    d.line([a, b], fill=color, width=width)
    import math
    ax, ay = a; bx, by = b
    ang = math.atan2(by-ay, bx-ax)
    for s in (ang+2.6, ang-2.6):
        hx = bx - head*math.cos(s); hy = by - head*math.sin(s)
        d.line([b, (hx, hy)], fill=color, width=width)

def save(im, name):
    im.save(os.path.join(OUT, name))
    print("OK", name)


# ============ 模块① 装备 ============
def f01_harness():
    im, d = fig(); title(d, "安全带", "腰环 / 腿环 / 两个系点 / 反扣")
    # 腰带环(上横)
    d.rounded_rectangle([300,200,1100,330], radius=60, outline=INK, width=10)
    # 两个系点(前侧两个环)
    circle(d, 700, 330, 46, INK, 8)
    # 反扣(双保险扣)
    d.rounded_rectangle([630,340,770,430], radius=20, outline=RED, width=8)
    label(d, (700, 385), "反扣", RED, 30)
    # 腿环(两个圈)
    circle(d, 520, 620, 120, INK, 10)
    circle(d, 880, 620, 120, INK, 10)
    label(d, (520, 620), "腿环", INK, 26)
    label(d, (880, 620), "腿环", INK, 26)
    # 腰带连接线
    line(d, (520, 470), (520, 520), INK, 10)
    line(d, (880, 470), (880, 520), INK, 10)
    # 标签
    label(d, (700, 300), "腰环", INK, 34)
    label(d, (700, 200), "前侧系点×2", BLUE, 30)
    line(d, (700, 240), (700, 310), BLUE, 4)
    save(im, "01_安全带.png")

def f02_carabiners():
    im, d = fig(); title(d, "主锁 · 三种锁型", "HMS梨形 / 直门D形 / 弯门O形 —— 锁门拧到底")
    def biner(cx, cy, w, h, col, name, gate_side):
        # 锁身：圆角梯形闭合框
        pts = [(cx-w/2, cy-h/2), (cx+w/2, cy-h/2), (cx+w/2, cy+h/2), (cx-w/2, cy+h/2)]
        d.rounded_rectangle([cx-w/2, cy-h/2, cx+w/2, cy+h/2], radius=w/4, outline=col, width=9)
        # 锁门(一段竖线)
        gx = cx+w/2-10 if gate_side == "r" else cx-w/2+10
        line(d, (gx, cy-h/2+18), (gx, cy+h/2-18), col, 7)
        label(d, (cx, cy+h/2+55), name, INK, 30)
    biner(280, 420, 170, 360, INK, "HMS 梨形", "r")
    biner(700, 420, 150, 300, BLUE, "直门 D 形", "r")
    biner(1120, 420, 130, 250, GREY, "弯门 O 形", "l")
    label(d, (700, 150), "锁门一律拧到底、朝外不贴岩壁", RED, 32)
    label(d, (700, 820), "HMS 用于打结/保护器；D 形受力大；O 形对称、常作连接", GREY, 28)
    save(im, "02_主锁三种.png")

def f03_rope():
    im, d = fig(); title(d, "动力绳检查", "绳皮破损 / 绳芯凹陷 / 绳尾")
    # 横向主绳
    rope(d, [(120, 360), (1280, 360)], 44, INK)
    # 绳皮切开露出绳芯(一段)
    d.rectangle([620, 360-44, 780, 360+44], fill="white")
    rope(d, [(620, 360), (780, 360)], 30, GREY)
    d.line([(620,360),(780,360)], fill=INK, width=6)
    label(d, (700, 360), "绳芯", GREY, 26)
    # 破损点
    circle(d, 960, 360, 30, RED, 8)
    label(d, (960, 300), "绳皮破损→报废", RED, 28)
    # 凹陷点
    d.arc([420-40,360-40,420+40,360+40], 20, 340, fill=BLUE, width=7)
    label(d, (420, 280), "手摸凹陷→报废", BLUE, 28)
    # 绳尾
    label(d, (180, 460), "绳尾(注意标记)", INK, 28)
    save(im, "03_动力绳.png")

def f04_belay_devices():
    im, d = fig(); title(d, "保护器 · MBD vs ABD", "板式ATC(手动制动) / GRIGRI(辅助锁定)")
    # ATC
    d.rounded_rectangle([140, 300, 560, 640], radius=30, outline=INK, width=10)
    d.rounded_rectangle([300, 300, 400, 640], radius=10, outline=INK, width=8)
    # 两绳槽
    circle(d, 230, 470, 46, INK, 8)
    circle(d, 470, 470, 46, INK, 8)
    label(d, (350, 700), "ATC · 手动制动", INK, 30)
    # GRIGRI
    d.rounded_rectangle([840, 260, 1260, 660], radius=60, outline=BLUE, width=10)
    d.arc([900,320,1200,620], 120, 420, fill=BLUE, width=10)
    circle(d, 1050, 480, 34, BLUE, 8)
    d.rounded_rectangle([880, 620, 1220, 700], radius=20, outline=BLUE, width=8)
    label(d, (1050, 760), "GRIGRI · 辅助锁定", BLUE, 30)
    label(d, (700, 120), "制动端永远朝自己", RED, 34)
    save(im, "04_保护器.png")

def f05_helmet_shoe():
    im, d = fig(); title(d, "头盔 & 攀岩鞋", "头盔系紧不晃 / 新手选平底、买紧一点")
    # 头盔(左)
    d.arc([160, 300, 640, 820], 200, 340, fill=INK, width=12)
    d.arc([160, 300, 640, 820], 20, 160, fill=INK, width=12)
    d.line([200, 500, 600, 500], fill=GREY, width=8)  # 下沿
    d.arc([260, 720, 540, 880], 200, 340, fill=INK, width=8)  # 系带
    label(d, (400, 900), "头盔", INK, 30)
    # 鞋(右)
    d.polygon([(820,760),(820,560),(960,520),(1180,560),(1260,640),(1260,760)], outline=BLUE, width=10)
    d.line([(900,760),(900,700)], fill=BLUE, width=8)
    label(d, (1040, 820), "攀岩鞋(平底/微弓)", BLUE, 30)
    label(d, (1040, 470), "脚尖发力、脚跟放低", GREY, 28)
    save(im, "05_头盔攀岩鞋.png")


# ============ 模块② 绳结 ============
def f06_figure8():
    im, d = fig(); title(d, "8 字穿返结", "五道全对 + 尾端≥20cm + 贴安全带")
    cx, cy = 700, 470
    # 8字主环(两圈)
    d.arc([cx-190, cy-190, cx+190, cy+190], 20, 300, fill=INK, width=30)
    d.arc([cx-170, cy-170, cx+170, cy+170], 200, 120, fill=INK, width=30)
    # 穿返尾绳(沿8字重走)示意：一段尾绳从结心穿出
    over(d, [(cx-10, cy+150), (cx+60, cy+230), (cx+180, cy+170)], 22, BLUE)
    label(d, (cx+300, cy+210), "尾端≥20cm", BLUE, 26)
    # 受力端
    rope(d, [(cx, cy-190), (cx, cy-360)], 30, RED)
    label(d, (cx, cy-430), "受力端", RED, 30)
    # 安全带环
    circle(d, cx, cy, 300, GREY, 4)
    save(im, "06_8字穿返结.png")

def f07_stopper():
    im, d = fig(); title(d, "绳尾结", "结贴末端 + 拉不动")
    cx, cy = 700, 470
    # 简单单结：一个环 + 绳尾穿过
    d.arc([cx-150, cy-150, cx+150, cy+150], 0, 300, fill=INK, width=28)
    over(d, [(cx+150, cy), (cx+230, cy+30)], 22, BLUE)
    rope(d, [(cx-150, cy), (cx-320, cy)], 28, INK)
    label(d, (cx-360, cy-70), "主绳", INK, 26)
    label(d, (cx+150, cy-130), "绳尾贴结", BLUE, 26)
    save(im, "07_绳尾结.png")

def f08_clove():
    im, d = fig(); title(d, "双套结", "两端都能收紧 + 锁门锁死 + 贴锁底")
    cx, cy = 700, 470
    # 竖锁(当作钢杆)
    rope(d, [(cx, cy-330), (cx, cy+330)], 34, GREY)
    label(d, (cx+90, cy), "主锁/锚点", GREY, 26)
    # 两圈交叉
    over(d, [(cx-190, cy-140), (cx, cy-60), (cx+120, cy-150)], 24, RED)
    over(d, [(cx-120, cy+150), (cx, cy+70), (cx+200, cy+40)], 24, BLUE)
    # 两端
    rope(d, [(cx-190, cy-140), (cx-360, cy-140)], 24, RED)
    label(d, (cx-320, cy-210), "受力端", RED, 26)
    rope(d, [(cx+200, cy+40), (cx+380, cy+40)], 24, BLUE)
    label(d, (cx+360, cy+120), "制动端", BLUE, 26)
    save(im, "08_双套结.png")

def f09_fishermans():
    im, d = fig(); title(d, "双渔人结", "两结一样大 + 尾端留足 + 能拆开")
    cy = 470
    # 左结(红绳绕蓝绳)
    rope(d, [(240, cy), (700, cy)], 26, BLUE)   # 蓝绳(横向主)
    over(d, [(360, cy-60), (360, cy+70), (360, cy-10)], 20, RED)  # 红绕
    # 右结(蓝绳绕红绳)
    rope(d, [(700, cy), (1160, cy)], 26, RED)   # 红绳(横向主)
    over(d, [(1040, cy-60), (1040, cy+70), (1040, cy-10)], 20, BLUE)
    # 尾端
    rope(d, [(360, cy-60), (360, cy-200)], 20, RED)
    rope(d, [(1040, cy-60), (1040, cy-200)], 20, BLUE)
    label(d, (360, cy-260), "尾端留足", RED, 26)
    label(d, (1040, cy-260), "尾端留足", BLUE, 26)
    label(d, (160, cy+80), "绳A", BLUE, 26)
    label(d, (1240, cy+80), "绳B", RED, 26)
    save(im, "09_双渔人结.png")

def f10_prusik():
    im, d = fig(); title(d, "抓结(普鲁士)", "推得上 + 受力锁死")
    cx, cy = 700, 500
    # 竖主绳
    rope(d, [(cx, cy-360), (cx, cy+360)], 40, INK)
    label(d, (cx+130, cy), "主绳", INK, 26)
    # 细绳绕3圈
    for i, dy in enumerate((-120, 0, 120)):
        over(d, [(cx-120, cy+dy), (cx+40, cy+dy-30), (cx+120, cy+dy)], 16, RED)
    # 两端向下
    rope(d, [(cx-120, cy-120), (cx-200, cy+120), (cx-180, cy+320)], 16, RED)
    rope(d, [(cx+120, cy+120), (cx+200, cy+120), (cx+180, cy+320)], 16, RED)
    label(d, (cx-230, cy+360), "抓结两端", RED, 26)
    label(d, (cx+230, cy+360), "受力锁死", RED, 26)
    save(im, "10_抓结.png")

def f11_munter():
    im, d = fig(); title(d, "意大利半扣(Munter)", "保护器丢失时的备份")
    cx, cy = 700, 470
    # 主锁(梨形)
    d.rounded_rectangle([cx-110, cy-200, cx+110, cy+240], radius=70, outline=INK, width=9)
    # 绳绕锁(一个交叉)
    rope(d, [(cx-300, cy-120), (cx, cy-80)], 26, RED)
    over(d, [(cx, cy-80), (cx+120, cy+60), (cx+40, cy+180)], 26, BLUE)
    rope(d, [(cx+40, cy+180), (cx-260, cy+220)], 26, BLUE)
    label(d, (cx-340, cy-160), "受力端", RED, 26)
    label(d, (cx-260, cy+280), "制动端(向下拉)", BLUE, 26)
    save(im, "11_意大利半扣.png")


# ============ 模块③ 保护 ============
def f12_belay5():
    im, d = fig(); title(d, "保护五步法", "MBD(ATC) · 左右手分别作制动手")
    steps = ["① 收绳", "② 下移", "③ 握紧", "④ 送绳", "⑤ 复位"]
    px = [160, 420, 680, 940, 1200]
    for i, (sx, s) in enumerate(zip(px, steps)):
        cx = sx; cy = 520
        # 身体(简画)
        circle(d, cx, cy-160, 44, INK, 8)
        d.line([(cx, cy-116), (cx, cy+40)], fill=INK, width=10)
        d.line([(cx, cy-60), (cx-70, cy+30)], fill=INK, width=8)
        d.line([(cx, cy-60), (cx+70, cy+30)], fill=INK, width=8)
        # 手
        circle(d, cx-70, cy+30, 20, RED, 6)
        circle(d, cx+70, cy+30, 20, BLUE, 6)
        label(d, (cx, cy+130), s, INK, 30)
    label(d, (700, 120), "制动手(蓝)全程不松", BLUE, 32)
    label(d, (700, 860), "五步循环：收→移→握→送→复位", GREY, 30)
    save(im, "12_保护五步法.png")

def f13_stance():
    im, d = fig(); title(d, "保护员站位", "站在坠落侧向偏移最小的位置")
    # 岩壁(左)
    d.rectangle([80, 200, 200, 800], fill=LGREY, outline=INK, width=6)
    label(d, (140, 500), "岩壁", GREY, 26)
    # 攀爬者(上)
    circle(d, 420, 300, 34, INK, 7)
    d.line([(420,334),(420,450)], fill=INK, width=9)
    d.line([(420,380),(360,440)], fill=INK, width=7)
    d.line([(420,380),(480,440)], fill=INK, width=7)
    label(d, (420, 250), "攀爬者", INK, 26)
    # 保护员(下)
    circle(d, 900, 620, 40, INK, 7)
    d.line([(900,660),(900,820)], fill=INK, width=10)
    d.line([(900,700),(840,800)], fill=INK, width=8)
    d.line([(900,700),(960,800)], fill=INK, width=8)
    label(d, (900, 880), "保护员", INK, 26)
    # 绳
    rope(d, [(420, 450), (430, 600), (900, 620)], 16, RED)
    # 地面锚点(保护员脚下)
    line(d, (840, 800), (760, 800), BLUE, 6)
    label(d, (700, 790), "地面锚点(防上提)", BLUE, 24)
    save(im, "13_保护员站位.png")

def f14_backup_transfer():
    im, d = fig(); title(d, "备份保护 & 受力交接", "绳不失控 = 始终有人握制动端")
    # 左：备份保护
    circle(d, 260, 420, 36, INK, 7)
    d.line([(260,456),(260,600)], fill=INK, width=9)
    circle(d, 560, 420, 36, INK, 7)
    d.line([(560,456),(560,600)], fill=INK, width=9)
    rope(d, [(260, 600), (560, 600)], 16, RED)
    circle(d, 410, 540, 26, BLUE, 6)  # 第二只手
    label(d, (410, 700), "备份保护：第二人再握一把", INK, 26)
    # 右：受力交接
    circle(d, 960, 420, 36, BLUE, 7)
    d.line([(960,456),(960,600)], fill=BLUE, width=9)
    circle(d, 1260, 420, 36, INK, 7)
    d.line([(1260,456),(1260,600)], fill=INK, width=9)
    rope(d, [(960, 600), (1260, 600)], 16, RED)
    arrow(d, (960, 520), (1260, 520), BLUE, 5)
    label(d, (1110, 700), "受力交接：A交B、绳不松", BLUE, 26)
    save(im, "14_备份保护_受力交接.png")


# ============ 模块④ 攀爬 ============
def f15_climb():
    im, d = fig(); title(d, "攀爬动作", "三点支撑 / 脚尖发力 / 读线")
    # 左：三点支撑
    circle(d, 240, 300, 34, INK, 7); d.line([(240,334),(240,470)], fill=INK, width=9)
    d.line([(240,380),(180,450)], fill=INK, width=7); d.line([(240,380),(300,450)], fill=INK, width=7)
    d.line([(240,470),(180,560)], fill=INK, width=7); d.line([(240,470),(300,560)], fill=INK, width=7)
    for px, py in ((180,450),(300,450),(180,560),(300,560)):
        circle(d, px, py, 12, RED, 5)
    label(d, (240, 640), "三点支撑(三手两脚稳三处)", INK, 24)
    # 中：脚法
    d.polygon([(560,560),(560,420),(660,400),(720,460),(700,560)], outline=BLUE, width=8)
    d.line([(590,560),(590,500)], fill=BLUE, width=6)
    arrow(d, (640, 500), (640, 420), BLUE, 5)
    label(d, (640, 640), "脚尖踩点、脚跟放低", BLUE, 24)
    # 右：读线
    d.rectangle([920, 380, 1040, 560], fill=LGREY, outline=INK, width=6)
    circle(d, 1080, 520, 16, RED, 5); circle(d, 1120, 470, 16, RED, 5); circle(d, 1060, 430, 16, RED, 5)
    arrow(d, (980, 520), (1080, 520), RED, 4)
    label(d, (1100, 640), "读线：看路书规划动作", GREY, 24)
    save(im, "15_攀爬动作.png")


# ============ 模块⑤ 建站 & 下降 ============
def f16_masterpoint():
    im, d = fig(); title(d, "master point 主受力点", "两点连点 + 均衡 + 误差≤30cm + ≤10分钟")
    # 两个挂片(上)
    for bx in (360, 1040):
        circle(d, bx, 220, 40, INK, 8)
        line(d, (bx, 260), (bx, 320), INK, 8)
        label(d, (bx, 160), "挂片", GREY, 24)
    # 两条扁带(等长)汇到主锁
    line(d, (360, 320), (700, 560), INK, 12)
    line(d, (1040, 320), (700, 560), INK, 12)
    # 主锁 + 受力点
    d.rounded_rectangle([640, 560, 760, 680], radius=40, outline=RED, width=10)
    label(d, (700, 620), "主锁", RED, 26)
    line(d, (700, 680), (700, 760), RED, 10)
    # 夹角标注
    arrow(d, (700, 330), (700, 400), GREY, 4)
    label(d, (700, 290), "夹角≤90°(越小越省力)", GREY, 24)
    save(im, "16_master_point.png")

def f17_bottom_top():
    im, d = fig(); title(d, "底部管理 vs 顶部管理", "保护员在下面 vs 从上面接近建站")
    # 左：底部管理
    d.rectangle([120, 220, 260, 620], fill=LGREY, outline=INK, width=6)
    circle(d, 190, 300, 20, RED, 5)
    rope(d, [(190, 320), (190, 620)], 14, INK)
    circle(d, 400, 620, 34, INK, 7); d.line([(400,654),(400,780)], fill=INK, width=9)
    rope(d, [(190, 620), (400, 620)], 16, RED)
    label(d, (260, 820), "底部管理：保护员在地面", INK, 26)
    # 右：顶部管理
    d.rectangle([900, 220, 1040, 620], fill=LGREY, outline=INK, width=6)
    circle(d, 970, 300, 20, RED, 5)
    circle(d, 970, 340, 34, INK, 7); d.line([(970,374),(970,560)], fill=INK, width=9)
    rope(d, [(970, 320), (970, 374)], 14, INK)
    label(d, (1040, 820), "顶部管理：教练从上面接近", BLUE, 26)
    save(im, "17_底部vs顶部管理.png")

def f18_pre_rig():
    im, d = fig(); title(d, "顶部接近(预架改向下降)", "降到 master point · ≤15分钟")
    circle(d, 700, 200, 40, INK, 8)   # 锚点
    label(d, (700, 140), "锚点", GREY, 24)
    rope(d, [(700, 240), (700, 520)], 30, INK)   # 主绳(下降股)
    # 改向下降装置
    d.rounded_rectangle([640, 520, 760, 640], radius=30, outline=BLUE, width=9)
    label(d, (700, 580), "改向", BLUE, 24)
    # 人(悬吊)
    circle(d, 700, 760, 36, INK, 7); d.line([(700,796),(700,900)], fill=INK, width=9)
    rope(d, [(700, 640), (700, 760)], 16, RED)
    arrow(d, (700, 430), (700, 500), BLUE, 5)
    label(d, (700, 390), "沿绳下降", BLUE, 26)
    save(im, "18_顶部接近.png")

def f19_release_3to1():
    im, d = fig(); title(d, "可释放下降(3:1)", "灾难结 + 第三只手 + 改向")
    circle(d, 700, 180, 40, INK, 8)
    label(d, (700, 120), "锚点", GREY, 24)
    # 主绳下降股 + 灾难结
    rope(d, [(700, 220), (700, 500)], 30, INK)
    d.arc([700-70, 480, 700+70, 620], 20, 300, fill=RED, width=12)
    label(d, (700, 680), "灾难结(锁住)", RED, 26)
    # 3:1 省力
    rope(d, [(620, 500), (540, 700)], 20, BLUE)
    circle(d, 540, 700, 34, BLUE, 8)   # 第三只手
    label(d, (430, 700), "第三只手", BLUE, 24)
    arrow(d, (540, 780), (540, 860), BLUE, 5)
    label(d, (540, 920), "省力提升", BLUE, 26)
    save(im, "19_可释放下降.png")

def f20_bolt_eval():
    im, d = fig(); title(d, "挂片评估", "评估≠自己放置 —— 看锈蚀/松动/方向")
    # 合格
    circle(d, 320, 360, 46, GRN, 8)
    line(d, (320, 406), (320, 470), GRN, 8)
    d.polygon([(260,470),(380,470),(380,540),(260,540)], outline=GRN, width=8)
    label(d, (320, 620), "合格：无锈、方向对", GRN, 26)
    # 锈蚀
    circle(d, 800, 360, 46, RED, 8)
    line(d, (800, 406), (800, 470), RED, 8)
    d.polygon([(740,470),(860,470),(860,540),(740,540)], outline=RED, width=8)
    d.line([(760,480),(780,520)], fill=RED, width=5)
    d.line([(820,480),(800,520)], fill=RED, width=5)
    label(d, (800, 620), "锈蚀/松动→不用", RED, 26)
    label(d, (700, 130), "只评估既有挂点，不自己打挂片", INK, 30)
    save(im, "20_挂片评估.png")


# ============ 互检 ============
def f21_check():
    im, d = fig(); title(d, "出发前互检 · 六项", "每一项都动手摸一下")
    items = ["头盔", "安全带反扣", "8字五道", "锁门", "保护器穿绳", "绳尾结"]
    ys = [240, 360, 480, 600, 720, 840]
    for i, (s, y) in enumerate(zip(items, ys)):
        d.rounded_rectangle([200, y-40, 320, y+40], radius=20, outline=INK, width=6)
        label(d, (260, y), str(i+1), RED, 40)
        label(d, (420, y), s, INK, 40)
    save(im, "21_互检六项.png")


def main():
    for f in [f01_harness, f02_carabiners, f03_rope, f04_belay_devices,
              f05_helmet_shoe, f06_figure8, f07_stopper, f08_clove,
              f09_fishermans, f10_prusik, f11_munter, f12_belay5,
              f13_stance, f14_backup_transfer, f15_climb, f16_masterpoint,
              f17_bottom_top, f18_pre_rig, f19_release_3to1, f20_bolt_eval, f21_check]:
        f()

if __name__ == "__main__":
    main()
    print("DONE", len(os.listdir(OUT)), "figs")
