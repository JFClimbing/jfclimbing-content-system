# -*- coding: utf-8 -*-
"""顶绳课程 图文版 —— 组装 HTML(内嵌配图) 供 Edge 打印 PDF."""
import os

BASE = r"D:\骄峰运营\workspace\顶绳课程_图文版"
FIGS = "figs"

# 每个知识点: (编号, 名称, 判据, 图文件名|None)
SECTIONS = [
    ("模块① 装备认识", "知道每件东西干嘛、会不会检查", [
        ("1.1", "安全带", "能口述并示范「腰环、腿环、系点、反扣」四处", "01_安全带.png"),
        ("1.2", "主锁（HMS / 直门 / 弯门）", "说清三种锁各用在哪；闭锁后锁门无回弹", "02_主锁三种.png"),
        ("1.3", "主绳（动力绳）", "逐段摸检一条绳并指出「该报废」的部位", "03_动力绳.png"),
        ("1.4", "保护器（MBD / ABD）", "一眼判断「绳穿反了没有」", "04_保护器.png"),
        ("1.5", "头盔", "扣好扣子，低头不滑落", "05_头盔攀岩鞋.png"),
        ("1.6", "攀岩鞋", "说出「鞋越穿越合脚、买紧一点」的原因", "05_头盔攀岩鞋.png"),
    ]),
    ("模块② 绳结系统", "哪个结系自己、哪个结保命、怎么算对", [
        ("2.1", "8 字穿返结（每次上绳）", "五道全对 + 尾端≥20cm + 结紧贴安全带", "06_8字穿返结.png"),
        ("2.2", "绳尾结", "结贴末端 + 拉不动（离末端一米＝无效）", "07_绳尾结.png"),
        ("2.3", "双套结（到站自保/连锚点）", "两端都能收紧 + 锁门锁死 + 结贴锁底", "08_双套结.png"),
        ("2.4", "双渔人结（两绳对接）", "两结一样大、尾端留足、能拆开", "09_双渔人结.png"),
        ("2.5", "抓结（下降备份/救援）", "推得上 + 受力锁死、不留磨痕", "10_抓结.png"),
        ("2.6", "意大利半扣（选学）", "左右手分别作制动各演示一次", "11_意大利半扣.png"),
    ]),
    ("模块③ 保护系统", "怎么给同伴收绳、怎么保证不放人（核心）", [
        ("3.1", "保护五步法", "五步按序、左右手分别作制动手各做一次", "12_保护五步法.png"),
        ("3.2", "MBD vs ABD 制动原理", "能说清「ABD 松手≠可以离开制动手」", "04_保护器.png"),
        ("3.3", "口令", "按顺序背出「准备爬/开始爬/爬/收紧/下降/落绳」", None),
        ("3.4", "保护员站位与地面锚点", "说清「为什么保护员自己也要被锚住/备份」", "13_保护员站位.png"),
        ("3.5", "备份保护", "判断「这条线路/这个保护员需不需要备份」", "14_备份保护_受力交接.png"),
        ("3.6", "受力交接", "完成一次受力状态下的保护交接", "14_备份保护_受力交接.png"),
    ]),
    ("模块④ 攀爬动作", "怎么爬省力、不慌", [
        ("4.1", "三点支撑与重心", "示范「手伸直、重心贴墙、脚发力」", "15_攀爬动作.png"),
        ("4.2", "脚法", "说清「为什么用脚尖不用脚掌」", "15_攀爬动作.png"),
        ("4.3", "读线与路书", "指出「下一个大点在哪、该往哪移重心」", "15_攀爬动作.png"),
        ("4.4", "休息与呼吸", "爬一条线能主动「挂住休息」一次", None),
    ]),
    ("模块⑤ 建站 & 下降应急", "到顶了怎么搭、怎么安全下来（教练主导）", [
        ("5.1", "锚点受力方向", "画出「向下承跟攀/向上承领攀」两种受力方向", "16_master_point.png"),
        ("5.2", "master point（主受力点）", "≤10 分钟搭好 + 误差≤30cm + 主锁自由转", "16_master_point.png"),
        ("5.3", "底部管理 vs 顶部管理", "说清两种方式的适用场景与差异", "17_底部vs顶部管理.png"),
        ("5.4", "顶部接近（预架改向下降）", "完成一次「预架下降→降到主受力点」（≤15 分钟）", "18_顶部接近.png"),
        ("5.5", "可释放教练下降", "能做「灾难结 + 第三只手 + 改向」完整释放", "19_可释放下降.png"),
        ("5.6", "评估螺栓/挂片", "指出「锈蚀/松动/方向不对」的挂点（评估≠放置）", "20_挂片评估.png"),
    ]),
    ("收尾：出发前互检", "每一项都动手摸一下", [
        ("6.1", "互检六项", "头盔→安全带反扣→8字五道→锁门→保护器穿绳→绳尾结，按序念出并动手摸", "21_互检六项.png"),
    ]),
]

css = """
* { box-sizing: border-box; margin:0; padding:0; }
body { font-family:'Noto Sans SC','Microsoft YaHei',sans-serif; color:#1f2430; background:#fff; }
.wrap { width: 210mm; margin:0 auto; padding: 0 0 40px; }
h1 { font-size: 30pt; padding: 18px 0 4px; }
.sub { font-size: 12pt; color:#7a8395; padding-bottom: 8px; }
.rules { font-size:10pt; color:#9aa1b0; border:1px solid #e3e6ec; border-radius:8px; padding:10px 14px; margin: 6px 0 20px; }
.mod { font-size:20pt; font-weight:700; color:#fff; background:#2b3a5c; border-radius:8px; padding:10px 16px; margin: 26px 0 6px; }
.mod-sub { font-size:11pt; color:#7a8395; margin-bottom:12px; padding-left:4px; }
.kp { border:1px solid #e6e9ef; border-radius:10px; padding:14px 16px; margin: 14px 0; page-break-inside: avoid; }
.kp h3 { font-size:14pt; margin-bottom:4px; }
.kp .no { color:#c0392b; font-weight:700; margin-right:6px; }
.kp .judge { font-size:11pt; color:#4a5468; margin-bottom:10px; }
.kp .judge b { color:#b03a2e; }
.kp img { width:100%; border-radius:6px; border:1px solid #eef0f4; }
.tip { font-size:10pt; color:#9aa1b0; text-align:center; padding-top:6px; }
"""

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def main():
    parts = ["<!doctype html><html><head><meta charset='utf-8'><style>", css, "</style></head><body><div class='wrap'>"]
    parts.append("<h1>顶绳课程 · 图文版</h1>")
    parts.append("<div class='sub'>从零到能独立完成一次顶绳（上绳 → 保护 → 攀爬 → 下降）｜ 21 张示意配图</div>")
    parts.append("<div class='rules'>口径：只做运动攀（连接既有挂点），不教传统攀；危险动作只演示正确版，错误示范只用手比。判据全部对标 PCIA 官方。</div>")

    for mod_title, mod_sub, kps in SECTIONS:
        parts.append(f"<div class='mod'>{esc(mod_title)}</div>")
        parts.append(f"<div class='mod-sub'>{esc(mod_sub)}</div>")
        for no, name, judge, img in kps:
            parts.append("<div class='kp'>")
            parts.append(f"<h3><span class='no'>{esc(no)}</span>{esc(name)}</h3>")
            parts.append(f"<div class='judge'><b>判据：</b>{esc(judge)}</div>")
            if img:
                parts.append(f"<img src='{FIGS}/{img}' />")
            parts.append("</div>")

    parts.append("<div class='tip'>本图文版由脚本生成，配图为清晰示意线稿；绳结图请在实拍对照下复核。</div>")
    parts.append("</div></body></html>")

    html = "".join(parts)
    out = os.path.join(BASE, "顶绳课程_图文版.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("WROTE", out, len(html), "bytes")

if __name__ == "__main__":
    main()
