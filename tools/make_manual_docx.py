# -*- coding: utf-8 -*-
"""生成《结组攀登技术手册》DOCX（粉丝版，按模块拆解）"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"D:\骄峰运营\野攀拍摄_可发微信\结组攀登技术手册_粉丝版_2026-12-13.docx"

BRAND = RGBColor(0x1F, 0x6F, 0x54)   # 深绿
GOLD  = RGBColor(0xC9, 0x8A, 0x14)   # 金
GREY  = RGBColor(0x66, 0x66, 0x66)

doc = Document()

# ---------- 页面与默认字体 ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.2)
sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)

style = doc.styles["Normal"]
style.font.name = "微软雅黑"
style.font.size = Pt(10.5)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "微软雅黑")
style.paragraph_format.space_after = Pt(4)
style.paragraph_format.line_spacing = 1.25


def set_east_asia(run, font="微软雅黑"):
    run.font.name = font
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts"); rpr.append(rfonts)
    rfonts.set(qn("w:eastAsia"), font)


def para(text="", size=10.5, bold=False, color=None, align=None, space_before=0, space_after=4, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if color is not None:
        r.font.color.rgb = color
    set_east_asia(r)
    return p


def heading(text, level=1):
    sizes = {1: 17, 2: 13.5, 3: 11.5}
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16 if level == 1 else 12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.size = Pt(sizes[level]); r.bold = True
    r.font.color.rgb = BRAND if level < 3 else RGBColor(0x22, 0x22, 0x22)
    set_east_asia(r)
    # 左侧竖线
    pPr = p._element.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single"); left.set(qn("w:sz"), str(18 if level == 1 else 12))
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), "1F6F54" if level < 3 else "C9C9C9")
    pbdr.append(left); pPr.append(pbdr)
    return p


def bullet(text, indent=0):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Cm(0.75 + indent * 0.6)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text); r.font.size = Pt(10.5)
    set_east_asia(r)
    return p


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def table(headers, rows, widths=None, header_fill="1F6F54", font_size=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        p.paragraph_format.space_after = Pt(1)
        r = p.add_run(h); r.bold = True; r.font.size = Pt(font_size)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_east_asia(r)
        shade(hdr[i], header_fill)
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for ci, val in enumerate(row):
            cells[ci].text = ""
            p = cells[ci].paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(str(val)); r.font.size = Pt(font_size)
            set_east_asia(r)
            if ri % 2 == 1:
                shade(cells[ci], "F4F7F5")
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def callout(text, bg="EAF3EE", border="1F6F54"):
    """单格提示框"""
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]
    c.text = ""
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text); r.font.size = Pt(10); set_east_asia(r)
    shade(c, bg)
    tcPr = c._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("left",):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "18")
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), border)
        borders.append(el)
    tcPr.append(borders)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def page_break():
    doc.add_page_break()


# ================= 封面 =================
for _ in range(5):
    doc.add_paragraph()
para("结 组 攀 登", size=30, bold=True, color=BRAND, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("技 术 手 册", size=30, bold=True, color=BRAND, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)
para("从系绳到尾  ·  12 个模块  ·  一句话判据", size=13, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)
para("骄峰  ·  阳朔攀岩", size=14, bold=True, color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
para("2026 年 12 月", size=11, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=60)
para("⚠ 本手册为个人技术分享，不替代现场指导与专业培训。", size=10, color=RGBColor(0xB0, 0x3A, 0x2E),
     align=WD_ALIGN_PARAGRAPH.CENTER)

page_break()

# ================= 使用说明 =================
heading("开始之前：这本手册怎么用", 1)
para("这本手册把「一次结组」拆成 12 个模块，每个模块只讲一个技术动作，并给一句可以自己验证的判据。", size=10.5)
para("判据的意思是：做到什么程度算对。没有判据的动作，练一百遍也不知道自己错在哪。", size=10.5)

heading("三个使用方式", 2)
bullet("先通读一遍，知道一次结组从头到尾要做什么（第 0 章是全景）")
bullet("按顺序练，每个模块练到能连着做 5 次不错，再去下一个")
bullet("去岩场前，直接用最后一章的「全流程检查」当清单")

heading("阅读约定", 2)
table(
    ["标记", "含义"],
    [
        ["判据", "自己能不能做对，就靠这一句判断"],
        ["为什么", "这个动作为什么必须这么做（不给只让你背的规则）"],
        ["常见错", "最常出错的地方，用眼看就能看出来"],
    ],
    widths=[3.2, 13.6],
)

callout("这本手册所有内容都只做技术分享，不替代现场指导。去岩场前，一定要跟有经验的攀登者一起走至少一次完整流程。")

page_break()

# ================= 第 0 章 全景 =================
heading("第 0 章｜一次结组，到底发生什么", 1)
para("结组不是「一个操作」，是一条流水线。先看清整条线，后面每个模块都是在补一个工位。", size=10.5)
table(
    ["#", "环节", "要做什么", "对应模块"],
    [
        ["1", "出发前", "装备、分工、天气、绳长", "第 9 章（全流程）"],
        ["2", "领攀", "挂快挂、放延长快挂、管绳", "第 4 章"],
        ["3", "到站", "把两个挂片连成一个受力点", "第 1 章"],
        ["4", "到站", "先把自己挂住（自保）", "第 2 章"],
        ["5", "保护", "保护跟攀上来", "第 3 章"],
        ["6", "收绳", "把上一段的绳收回", "第 5 章"],
        ["7", "交接", "换谁领攀", "第 6 章"],
        ["8", "下撤", "绳降、接绳再降、撤退", "第 7、8 章"],
    ],
    widths=[1.0, 2.6, 9.4, 3.8],
)
callout("七环节的顺序有权威依据：BMC《New Rock Climbers》的教学顺序是 Building belays → Attaching to anchors → "
        "Belaying the second；PCIA 把下降与救援放在课程最后。按这个顺序学，不会走回头路。")

page_break()

# ================= 第 1 章 建站 =================
heading("第 1 章｜建站：两个挂片连成一个点", 1)
para("到站之后，第一个要做的不是休息，是把两个挂片连成一个受力点——这个点叫 master point。"
     "后面所有操作（自保、保护、收绳）都挂在它上面。", size=10.5)

heading("判据", 2)
bullet("十分钟内搭好")
bullet("两条腿误差不超过 30 厘米")
bullet("主锁能自由转动")

heading("三个步骤", 2)
table(
    ["步骤", "怎么做", "为什么"],
    [
        ["①", "每个挂片各挂一把快挂，锁门朝外", "锁门贴着岩壁会被压开，只剩 30% 强度"],
        ["②", "扁带依次穿过两把锁，拉平两条腿", "两腿不等长，力就不均分，全压到短的那边"],
        ["③", "汇合点挂一把主锁（扣死锁门）", "master point 要能自由转动，方便观察和调整"],
    ],
    widths=[1.4, 8.0, 7.4],
)

heading("常见错", 2)
bullet("只挂一个挂片——没有备份，等于只有一个保护点")
bullet("锁门被压到岩壁——受力时锁门可能被岩壁顶开")
bullet("两条腿差太多——受力全压到一侧，另一侧形同虚设")

callout("参考：PCIA SPI 的硬指标是 master point 搭建 ≤10 分钟、误差 ≤ ±12 英寸（约 30 厘米）；"
        "Petzl 明确要求「不要留下无法观察的主锁」。")

page_break()

# ================= 第 2 章 自保 =================
heading("第 2 章｜自保：到站先把自己挂住", 1)
para("人站到站上的第一件事，是把自己挂住。手一旦腾不开，就要有第二条命。", size=10.5)

heading("判据", 2)
bullet("双手离开，人还稳稳挂在站上")
bullet("单手三秒内能把长度调好")
bullet("锁门锁死")

heading("怎么做（双套结自保）", 2)
table(
    ["步骤", "要点"],
    [
        ["①", "绳从主锁穿过，主锁扣在站上（扣死锁门）"],
        ["②", "打一个双套结（Clove Hitch），两边一起拉紧"],
        ["③", "长度调到站着舒服、坐着也能停"],
    ],
    widths=[1.4, 15.4],
)

heading("常见错", 2)
bullet("挂在装备环上——装备环不承重")
bullet("留太长——人往下滑，容易撞站")
bullet("锁门没锁死——受力时可能被顶开")

callout("受力之后主锁会被绳子挤压、贴住岩壁，再想调就难了。这时候要用慢速打法把受力方向转开，"
        "而不是硬掰。这一点在第 3 章「双套建站」的视频里专门讲过。")

page_break()

# ================= 第 3 章 站上保护 =================
heading("第 3 章｜站上保护：三种方式，力走的不是同一条路", 1)
para("保护跟攀上来时，保护器扣在哪，决定了冲坠的力先走到哪里。", size=10.5)

heading("三种方式", 2)
table(
    ["方式", "怎么扣", "力先走到", "优点 / 缺点"],
    [
        ["直接", "保护器直接扣在站的 master point 上", "站", "站承全部力，站扛得住；但站会被拽得厉害"],
        ["间接", "保护器扣在自己的保护环上", "你 → 站", "力被身体缓冲；但你得站得稳、往后撤"],
        ["半直接", "两头都连", "两头分担", "折中；连接步骤最多，容易出错"],
    ],
    widths=[2.0, 6.8, 2.6, 5.4],
)

heading("判据", 2)
bullet("能画出三种方式里，力从哪走到哪")
bullet("知道自己当时用的是哪一种，以及为什么")

heading("常见错", 2)
bullet("扣在同一把锁上（同一个点受两次力）")
bullet("站在站的正下方（被拽时无处可退）")
bullet("绳从保护器出来还拐一个弯（摩擦方向变了，制动手会失效）")

heading("ATC 上方保护的四个检查（开保护前走一遍）", 3)
table(
    ["#", "检查什么"],
    [
        ["①", "从挂片处开始，看锁门是否锁紧"],
        ["②", "双 8 收紧，平顺、无空隙"],
        ["③", "主绳入 ATC 的方向对不对（最容易搞错的一步）"],
        ["④", "收紧保护端，跟攀爬者沟通，才能开始"],
    ],
    widths=[1.4, 15.4],
)

page_break()

# ================= 第 4 章 领攀 =================
heading("第 4 章｜领攀：快挂、管绳、别拖绳", 1)
para("往上爬的时候，两个动作决定后面好不好保护：快挂怎么挂、绳放在哪。", size=10.5)

heading("快挂", 2)
table(
    ["要点", "怎么做", "为什么"],
    [
        ["锁门方向", "锁门朝外、背离行进方向", "锁门被岩壁压住会被顶开"],
        ["反向快挂", "只用在需要反向受力或防退出时", "常规用会把绳拖得更紧"],
        ["延长快挂", "路线蜿蜒、翻屋檐、横移时用", "减少 rope drag，绳子不那么难抽"],
    ],
    widths=[2.4, 7.0, 7.4],
)

callout("Petzl 原文：Extendable quickdraws help prevent rope drag on a pitch, for example if the route "
        "wanders or when passing a roof.")

heading("绳管理", 2)
bullet("绳尾朝下、走直线，不要让绳从腿中间穿过去")
bullet("长路线、风大时，绳会比想象中更容易缠")
bullet("绳打结、绳缠腿，是领攀最常见也最危险的低级错误")

heading("判据", 2)
bullet("每一把快挂的锁门都朝外、能看见")
bullet("挂完继续往上爬时，绳子不往身上绕")

page_break()

# ================= 第 5 章 收绳 =================
heading("第 5 章｜跟攀收绳：绳堆错一边，下一段就得重收", 1)
para("跟攀上来之后，上一段的绳全在你身上。收没收好，决定下一段能不能直接给绳。", size=10.5)

heading("判据", 2)
bullet("收完能直接给绳")
bullet("中间不打结、不倒绳")

heading("怎么做（蝴蝶盘）", 2)
table(
    ["步骤", "要点"],
    [
        ["①", "两只手张开，绳在两手之间来回折，一次折一臂长"],
        ["②", "每一圈都比上一圈短一点"],
        ["③", "折完把圈收拢，用余绳绕一道，把圈塞进去"],
        ["④", "拎起来不散，挂回安全带上"],
    ],
    widths=[1.4, 15.4],
)

heading("常见错", 2)
bullet("绳直接堆在脚底下——会绊、会踩、会打结")
bullet("绕的时候缠成麻花——下一段给绳就卡")

page_break()

# ================= 第 6 章 交接 =================
heading("第 6 章｜交替领攀交接：6 个步骤，错一步就返工", 1)
para("交替领攀，交接是唯一一个「两个人同时在场却可能没人保护」的窗口。", size=10.5)

heading("交接 6 步", 2)
table(
    ["#", "步骤", "口令"],
    [
        ["①", "装备先给跟攀者", "「装备给你了」"],
        ["②", "绳尾交给对方", "「绳给你了」"],
        ["③", "保护器转移", "「保护器给你」"],
        ["④", "确认双方都扣好、锁门锁死", "「都扣好了吗」"],
        ["⑤", "保护者接管并确认可以开始", "「我保护好了」"],
        ["⑥", "领攀者再动身", "「开始爬」"],
    ],
    widths=[1.2, 8.0, 7.6],
)

heading("判据", 2)
bullet("能背出 6 步顺序")
bullet("交接过程中任何时刻都有人处在保护状态")
bullet("交接完不返工（不用回头找装备、找绳）")

callout("PCIA 的 belay transitions 是单独的教学单元。核心只有一句：交接时，先接手保护，再交装备。")

page_break()

# ================= 第 7 章 绳降 =================
heading("第 7 章｜绳降：抽不回来？三个原因", 1)
para("下撤最危险，因为它发生在一天里最累、最急、最黑的时候。", size=10.5)

heading("判据", 2)
bullet("抽绳一次成功")
bullet("两根绳的绳尾都打了结")
bullet("绳尾长度足够（至少 30 厘米的尾，加上打结的余量）")

heading("三个抽不回来的原因", 2)
table(
    ["原因", "怎么发现", "怎么处理"],
    [
        ["绳尾没打结", "抽绳时一头先滑出去", "永远先打结；这是少数「保命级」的习惯"],
        ["绳子在岩壁缝隙里卡住", "抽得动但很费力", "改变抽绳方向，必要时有人上去解"],
        ["绳长不够 / 接绳没接好", "下降到一半发现绳不够", "接绳再降见第 8 章"],
    ],
    widths=[4.0, 5.4, 7.4],
)

callout("Petzl 原文：Tying a knot at the end of the rope is a necessary precaution in a variety of situations "
        "(long rappel, poor visibility, fatigue).")

page_break()

# ================= 第 8 章 接绳与撤退 =================
heading("第 8 章｜接绳再降与多段撤退", 1)

heading("8.1 接绳再降", 2)
para("只有当一根绳不够长时才接绳。接对了，是一段路；接错了，下不来。", size=10.5)
table(
    ["要点", "怎么做", "为什么"],
    [
        ["两绳对接", "双渔人结（Double Fisherman's）", "结体小、不易松、能过绳圈"],
        ["直径不同", "用平结 + 止结，或双渔人", "平结在异径绳上会翻卷、吃尾"],
        ["尾端", "每条绳尾单独打结，留足 30 cm", "防止绳尾从保护器/绳圈滑出"],
    ],
    widths=[2.6, 6.6, 7.6],
)

heading("判据", 2)
bullet("两个结一样大、相向贴合")
bullet("四个绳股分别收紧（不是只拉两根主绳）")
bullet("每条绳尾留 ≥30 厘米")

heading("8.2 多段撤退", 2)
para("什么时候该撤，比怎么撤更重要。多数事故不是技术不够，是不肯撤。", size=10.5)
bullet("天气变、时间不够、有人状态不对——三个条件任何一个出现，就该考虑撤")
bullet("撤退要保证：绳能完整回收、有备份、下降点可拆")
bullet("「硬爬」是最危险的选择")

heading("判据", 2)
bullet("绳能完整收回，不留一段在岩壁上")
bullet("下降点可回收，最后一个人也能安全下到")

page_break()

# ================= 第 9 章 全流程检查 =================
heading("第 9 章｜出发前与全流程检查（打印贴包上）", 1)

heading("出发前 9 项核对", 2)
table(
    ["#", "检查", "看什么"],
    [
        ["①", "装备清单", "绳、安全带、头盔、锁、保护器、快挂、扁带、辅绳"],
        ["②", "绳况", "有无磨损、切口、僵化；绳长是否够"],
        ["③", "头盔", "有无裂纹、带子是否老化"],
        ["④", "安全带", "腿环反扣、腰环收紧、保护环完好"],
        ["⑤", "8 字穿返", "五道都在、尾端留够、结贴安全带"],
        ["⑥", "主锁", "锁门锁死、朝外"],
        ["⑦", "保护器", "装绳方向正确、两绳股都进槽"],
        ["⑧", "绳尾结", "两根绳尾都打了结"],
        ["⑨", "分工与沟通", "谁领攀、谁保护、口令统一、手机/撤退方案"],
    ],
    widths=[1.0, 3.0, 12.8],
)

heading("全流程一遍（顺序不能乱）", 2)
table(
    ["顺序", "动作", "这一句判据"],
    [
        ["1", "出发前 9 项核对", "9 项都能念出来"],
        ["2", "领攀挂快挂", "锁门都朝外"],
        ["3", "到站建站", "两腿 ≤30cm、主锁能转"],
        ["4", "自保", "双手离开仍挂在站上"],
        ["5", "站上保护", "能说出力走到哪"],
        ["6", "跟攀收绳", "收完能直接给绳"],
        ["7", "交替领攀交接", "6 步不返工"],
        ["8", "下降 / 撤退", "绳尾打结、绳能收回"],
    ],
    widths=[1.2, 6.4, 9.2],
)

callout("这套顺序的依据：BMC 的「先建站 → 再挂自保 → 再保护跟攀」，PCIA 把下降与救援放在课程最后。"
        "练习的时候不要跳步——跳过的每一步，岩场上都会还回来。", bg="FFF6E0", border="C98A14")

page_break()

# ================= 练习建议 =================
heading("附录｜六周练习建议（在家就能练）", 1)
para("器材：20 米旧绳、6mm 辅绳、三把锁、一条扁带、两瓶水（当配重）。", size=10.5)

table(
    ["周", "练什么", "判据"],
    [
        ["第 1 周", "8 字穿返 + 双套结", "各 5 次全对，30 秒内完成"],
        ["第 2 周", "建站（两个挂片连成一个点）", "≤10 分钟、误差 ≤30cm"],
        ["第 3 周", "自保 + 保护手法", "双手离开人挂在站上，三秒调长度"],
        ["第 4 周", "蝴蝶收绳", "收完能直接给绳、不打结"],
        ["第 5 周", "交接 6 步", "背得出来，交接不返工"],
        ["第 6 周", "全流程串联", "完整走一遍不跳步"],
    ],
    widths=[2.2, 7.6, 7.0],
)

callout("室内练不了的东西：冲坠、真实受力判断、绳降抽绳、路线阅读与撤退决策。"
        "这些必须去岩场，而且必须有人看着练。", bg="FDECEC", border="B03A2E")

# ================= 结尾 =================
doc.add_paragraph()
para("——  技术分享  ·  不替代现场指导  ——", size=10, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10)
para("骄峰 · 阳朔攀岩 · 2026.12", size=9, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
doc.save(OUT)
print("saved:", OUT, os.path.getsize(OUT) // 1024, "KB")
