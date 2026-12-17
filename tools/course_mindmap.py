# -*- coding: utf-8 -*-
"""生成顶绳课程思维导图 PNG + 课程大纲 MD"""
import os, json, textwrap

OUTDIR = r"D:\骄峰运营\野攀拍摄_可发微信"
WORK = r"D:\骄峰运营\workspace\mindmap"
os.makedirs(WORK, exist_ok=True)

BRANCHES_LEFT = [
    dict(key="B1", title="① 行前准备", color="#E4572E", items=[
        "装备清单：绳 60m / 安全带 / 头盔 / ATC+主锁 / 快挂 6–8 / 扁带 / 辅绳",
        "保险与风险告知（上墙前签字留痕）",
        "岩场与天气：雨后 24h 不上；人少时段",
    ]),
    dict(key="B2", title="② 基础动作", color="#F3A712", items=[
        "三个结：八字 / 双渔人 / 布林 + 备份结",
        "装备检查：磨损、锁门、绳尾",
        "互检：锁门·绳尾·穿环方向（未互检＝否定项）",
    ]),
    dict(key="B3", title="③ 核心：保护", color="#17A2B8", items=[
        "ATC 五步：提 · 压 · 握 · 换握 · 扶",
        "收绳 / 给绳 / 下降，制动手不离绳",
        "三个错：松手抓保护端、只握保护器、一次给太多",
    ]),
]
BRANCHES_RIGHT = [
    dict(key="B4", title="④ 顶绳操作", color="#2E86AB", items=[
        "穿环 + 反向穿回（不是半挂）",
        "绳尾打结：防下降时脱出",
        "自保：牛尾 / 自锁，先自保后撤手",
    ]),
    dict(key="B5", title="⑤ 攀登与撤离", color="#6A4C93", items=[
        "脚法、重心、休息位（省力比力量重要）",
        "口令：攀爬·收紧·给绳·下降·到顶",
        "拆站顺序：先解绳端，再解挂端",
    ]),
    dict(key="B6", title="⑥ 结业验收", color="#2A9D8F", items=[
        "独立完成 6 项（见大纲考核表）",
        "常见不通过：互检漏项、换手松手、拆站顺序错",
        "下一步：先锋课 / 结组课",
    ]),
]

W, H = 1600, 1000
CX, CY = 800, 500
CENTER_W, CENTER_H = 340, 150
NODE_W = 470
TITLE_H = 50
LINE_H = 36
PAD = 18

def node_h(b):
    return TITLE_H + len(b["items"]) * LINE_H + PAD * 2

def build_html():
    svg_paths = []
    divs = []
    # 中心
    divs.append(f'''
    <div class="center" style="left:{CX-CENTER_W/2}px;top:{CY-CENTER_H/2}px;width:{CENTER_W}px;height:{CENTER_H}px;">
      <div class="ct">顶绳课程</div>
      <div class="cs">从 0 到第一次独立上墙</div>
      <div class="cb">体验 · 操作 · 保护 · 撤离</div>
    </div>''')

    # 左右分支 y 位置
    ys = [110, 400, 690]
    for side, branches in (("L", BRANCHES_LEFT), ("R", BRANCHES_RIGHT)):
        for b, y in zip(branches, ys):
            h = node_h(b)
            if side == "L":
                x = 90
                tip = (x + NODE_W, y + h / 2)
                start = (CX - CENTER_W / 2, CY + (y + h/2 - CY) * 0.18)
                path = f'M {start[0]} {start[1]} C {start[0]-120} {start[1]}, {tip[0]+120} {tip[1]}, {tip[0]} {tip[1]}'
            else:
                x = W - 90 - NODE_W
                tip = (x, y + h / 2)
                start = (CX + CENTER_W / 2, CY + (y + h/2 - CY) * 0.18)
                path = f'M {start[0]} {start[1]} C {start[0]+120} {start[1]}, {tip[0]-120} {tip[1]}, {tip[0]} {tip[1]}'
            svg_paths.append(
                f'<path d="{path}" stroke="{b["color"]}" stroke-width="3" fill="none" opacity="0.85"/>'
            )
            items = "".join(
                f'<div class="it"><span class="dot" style="background:{b["color"]}"></span>{it}</div>'
                for it in b["items"]
            )
            divs.append(f'''
            <div class="node" style="left:{x}px;top:{y}px;width:{NODE_W}px;">
              <div class="nt" style="background:{b["color"]}">{b["title"]}</div>
              <div class="nb">{items}</div>
            </div>''')

    # 底部条
    divs.append('''
    <div class="foot">
      <span class="f1">半日体验 2.5–3h</span>
      <span class="f2">两天课 Day1 地面 + Day2 上墙</span>
      <span class="f3">考核：6 项独立完成即结业</span>
    </div>''')

    html = f'''<!doctype html><html><head><meta charset="utf-8">
<style>
  @font-face {{
    font-family: "NotoSC";
    src: local("Noto Sans SC"), local("Source Han Sans SC"), local("Microsoft YaHei");
  }}
  * {{ box-sizing: border-box; }}
  html,body {{ margin:0; padding:0; background:#0b0d10; }}
  .stage {{ position:relative; width:{W}px; height:{H}px; background:
      radial-gradient(1200px 700px at 50% 45%, #14181d 0%, #0b0d10 70%); font-family:"NotoSC", "Microsoft YaHei", sans-serif; }}
  svg {{ position:absolute; inset:0; }}
  .center {{ position:absolute; border-radius:26px; background:linear-gradient(160deg,#FFC72C,#F0A500);
      display:flex; flex-direction:column; align-items:center; justify-content:center; color:#101214;
      box-shadow:0 18px 50px rgba(255,199,44,.28); }}
  .ct {{ font-size:52px; font-weight:900; letter-spacing:2px; line-height:1.1; }}
  .cs {{ font-size:19px; font-weight:700; margin-top:8px; opacity:.85; }}
  .cb {{ font-size:15px; margin-top:6px; opacity:.65; letter-spacing:1px; }}
  .node {{ position:absolute; border-radius:18px; background:#14181d; border:1px solid #232a31;
      box-shadow:0 10px 30px rgba(0,0,0,.45); overflow:hidden; }}
  .nt {{ padding:{TITLE_H/2 - 14:.0f}px 18px; font-size:25px; font-weight:900; color:#0b0d10; letter-spacing:1px; }}
  .nb {{ padding:{PAD}px 18px {PAD}px 18px; }}
  .it {{ font-size:18px; line-height:1.55; color:#E8ECE9; margin-bottom:6px; padding-left:18px; position:relative; }}
  .dot {{ position:absolute; left:0; top:9px; width:8px; height:8px; border-radius:50%; }}
  .foot {{ position:absolute; left:0; right:0; bottom:26px; display:flex; justify-content:center; gap:26px; }}
  .foot span {{ font-size:17px; padding:10px 18px; border-radius:999px; border:1px solid #2c343c; color:#cfd6d3; background:#12161b; }}
  .f1 {{ color:#FFC72C !important; border-color:#5a4a12 !important; }}
  .f2 {{ color:#8fd3c7 !important; border-color:#274a45 !important; }}
  .f3 {{ color:#c9b6ff !important; border-color:#3b2f5c !important; }}
</style></head><body>
<div class="stage">
  <svg width="{W}" height="{H}">{''.join(svg_paths)}</svg>
  {''.join(divs)}
</div></body></html>'''
    p = os.path.join(WORK, "mindmap.html")
    open(p, "w", encoding="utf-8").write(html)
    return p

def render(html_path):
    from playwright.sync_api import sync_playwright
    png = os.path.join(OUTDIR, "顶绳课程_思维导图_2026-11-07.png")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
        pg.goto("file:///" + html_path.replace("\\", "/"))
        pg.wait_for_timeout(600)
        pg.screenshot(path=png, clip={"x": 0, "y": 0, "width": W, "height": H})
        b.close()
    return png

if __name__ == "__main__":
    hp = build_html()
    out = render(hp)
    print("PNG:", out, os.path.getsize(out) // 1024, "KB")
