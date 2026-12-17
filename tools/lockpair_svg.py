"""
2026-11-18 第 13 期「配什么主锁」—— 立式拟真图（白底、等距视、可做数字平移）

纯 SVG 手绘几何：
  主锁 = 圆角矩形框架 + 丝扣锁门（带滚花螺纹段）+ 锁背刻字
  龟龟/ATC = 侧板 + 凸轮/摩擦槽 + 挂点孔

坐标单位与真实尺寸成比例（真实换算比例写在图例里）：
  GRIGRI 4 / ATTACHE BAR 画面主锁宽度约 60 mm
  ATC-Guide / PearlLock 画面主锁宽度约 60 mm
输出：figures/lockpair_live/index.html（可做相机平移/缩放），及两页静态 PNG 规格
"""
import os, math, json

OUT = r"D:\骄峰运营\figures\lockpair_live"
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- 主锁几何
def carabiner(cx, cy, scale, H, color, gate_side="right", rail_color="#c9ced6", label="", shoulder=True):
    """HMS 梨形主锁，竖向。返回 SVG 片段（含 transform）。"""
    w = 62 * H            # 视觉宽度
    h = 118 * H
    sw = 7.2 * H          # 杆径
    s = scale
    g = [f'<g transform="translate({cx},{cy}) scale({s})">']
    # 外轮廓（梨形：上宽下略收）
    path = (
        f'M 0 {-h/2}'
        f' C {w*0.62} {-h/2}, {w*0.60} {-h*0.10}, {w*0.52} {h*0.18}'
        f' C {w*0.44} {h*0.46}, {w*0.30} {h/2}, 0 {h/2}'
        f' C {-w*0.30} {h/2}, {-w*0.44} {h*0.46}, {-w*0.52} {h*0.18}'
        f' C {-w*0.60} {-h*0.10}, {-w*0.62} {-h/2}, 0 {-h/2} Z'
    )
    g.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{sw*2}" '
             f'stroke-linejoin="round"/>')
    # 高光（左上）
    g.append(f'<path d="{path}" fill="none" stroke="white" stroke-opacity="0.35" '
             f'stroke-width="{sw*0.45}" transform="translate(-1.6,-1.6)"/>')
    # 锁门（右侧直段 + 丝扣）
    gx = w * 0.46
    g.append(f'<rect x="{gx-sw*0.85}" y="{-h*0.22}" width="{sw*1.7}" height="{h*0.52}" '
             f'rx="{sw*0.7}" fill="{rail_color}" stroke="{color}" stroke-width="{sw*0.25}"/>')
    # 滚花螺纹
    n = 10
    for i in range(n):
        y = -h*0.18 + i * (h*0.44/n)
        g.append(f'<line x1="{gx-sw*0.8}" y1="{y}" x2="{gx+sw*0.8}" y2="{y}" '
                 f'stroke="{color}" stroke-opacity="0.55" stroke-width="{sw*0.16}"/>')
    # 红环（未锁指示）
    g.append(f'<rect x="{gx-sw*0.85}" y="{-h*0.30}" width="{sw*1.7}" height="{h*0.045}" '
             f'fill="#d8362a"/>')
    # 刻字
    if label:
        g.append(f'<text x="{-w*0.30}" y="{h*0.02}" font-size="{h*0.075}" fill="{color}" '
                 f'font-family="Noto Sans SC,sans-serif" font-weight="700" '
                 f'transform="rotate(90 {-w*0.30},{h*0.02})">{label}</text>')
    g.append('</g>')
    return "\n".join(g)


def grigri(cx, cy, scale, H, body="#3a3f47", accent="#ff8a1e"):
    """GRIGRI 4：侧板 + 凸轮 + 手柄 + 挂点。H 为高度像素基准。"""
    w, h = 58 * H, 96 * H
    s = scale
    g = [f'<g transform="translate({cx},{cy}) scale({s})">']
    # 外框（水滴形侧板）
    path = (
        f'M {-w*0.42} {-h*0.34}'
        f' C {-w*0.10} {-h*0.52}, {w*0.34} {-h*0.48}, {w*0.46} {-h*0.10}'
        f' C {w*0.56} {h*0.22}, {w*0.30} {h*0.46}, {-w*0.05} {h*0.44}'
        f' C {-w*0.40} {h*0.42}, {-w*0.60} {h*0.06}, {-w*0.42} {-h*0.34} Z'
    )
    g.append(f'<path d="{path}" fill="{body}" stroke="#14161a" stroke-width="2"/>')
    # 凸轮（偏心）
    g.append(f'<g transform="translate({-w*0.10},{-h*0.02}) rotate(-28)">'
             f'<ellipse rx="{w*0.22}" ry="{h*0.20}" fill="#8d939c" stroke="#14161a" stroke-width="1.6"/>'
             f'<ellipse rx="{w*0.14}" ry="{h*0.12}" fill="none" stroke="#14161a" stroke-width="1.2"/>'
             '</g>')
    # 绳槽
    g.append(f'<path d="M {-w*0.05} {-h*0.46} C {w*0.10} {-h*0.20}, {w*0.02} {h*0.10}, {w*0.24} {h*0.40}" '
             f'fill="none" stroke="#59606a" stroke-width="{H*5.2}" stroke-linecap="round"/>')
    # 手柄
    g.append(f'<path d="M {w*0.22} {h*0.20} q {w*0.30} {h*0.16}, {w*0.10} {h*0.34} q {-w*0.14} {h*0.10}, {-w*0.24} {-h*0.02} z" '
             f'fill="{accent}" stroke="#14161a" stroke-width="1.6"/>')
    # 挂点孔
    g.append(f'<circle cx="{-w*0.40}" cy="{-h*0.30}" r="{w*0.10}" fill="#ffffff" stroke="#14161a" stroke-width="1.6"/>')
    # 挂绳（橙）
    g.append(f'<path d="M {w*0.24} {h*0.42} q {w*0.60} {h*0.30}, {w*0.02} {h*0.72}" fill="none" '
             f'stroke="{accent}" stroke-width="{H*5.2}" stroke-linecap="round"/>')
    g.append('</g>')
    return "\n".join(g)


def atc_guide(cx, cy, scale, H, body="#22262c"):
    """ATC-Guide：双槽管式 + 导轨孔。"""
    w, h = 46 * H, 66 * H
    s = scale
    g = [f'<g transform="translate({cx},{cy}) scale({s})">']
    path = (
        f'M {-w*0.50} {-h*0.34}'
        f' L {w*0.50} {-h*0.34}'
        f' C {w*0.62} {h*0.02}, {w*0.30} {h*0.34}, {w*0.12} {h*0.46}'
        f' L {-w*0.12} {h*0.46}'
        f' C {-w*0.30} {h*0.34}, {-w*0.62} {h*0.02}, {-w*0.50} {-h*0.34} Z'
    )
    g.append(f'<path d="{path}" fill="{body}" stroke="#0e1013" stroke-width="2"/>')
    # 双绳槽
    for dx in (-w*0.20, w*0.20):
        g.append(f'<rect x="{dx - w*0.10}" y="{-h*0.28}" width="{w*0.20}" height="{h*0.42}" '
                 f'rx="{w*0.05}" fill="#2f343b" stroke="#0e1013" stroke-width="1"/>')
    # 导轨孔
    g.append(f'<circle cx="0" cy="{h*0.30}" r="{w*0.16}" fill="#ffffff" stroke="#0e1013" stroke-width="1.6"/>')
    # 钢丝绳环
    g.append(f'<path d="M {-w*0.12} {h*0.46} C {-w*0.10} {h*0.86}, {w*0.10} {h*0.86}, {w*0.12} {h*0.46}" '
             f'fill="none" stroke="#dfe3e8" stroke-width="{H*3.6}"/>')
    g.append('</g>')
    return "\n".join(g)


# ---------------------------------------------------------------- 页面
def page(title, subtitle, left_svg, right_svg, caption_l, caption_r, note):
    return f"""
<section class="frame">
  <header>
    <div class="t">{title}</div>
    <div class="s">{subtitle}</div>
  </header>
  <div class="stage">
    <div class="panel">
      <div class="cap">{caption_l}</div>
      <svg viewBox="0 0 520 640" width="100%" height="100%">{left_svg}</svg>
    </div>
    <div class="mid">+</div>
    <div class="panel">
      <div class="cap">{caption_r}</div>
      <svg viewBox="0 0 520 640" width="100%" height="100%">{right_svg}</svg>
    </div>
  </div>
  <div class="note">{note}</div>
</section>"""

H1 = 2.0
grigri_svg = grigri(250, 300, 2.0, 1.9)
attache_svg = carabiner(260, 310, 1.75, 2.0, "#f2a71b", "right", label="ATTACHE")
atc_svg = atc_guide(260, 320, 2.6, 1.8)
pearl_svg = carabiner(260, 310, 1.75, 2.0, "#20252c", "right", rail_color="#8d939c", label="PEARLOCK")

pages = []
pages.append(page(
    "龟龟 4 代（GRIGRI 4）",
    "配 Petzl ATTACHE BAR —— 梨形 HMS",
    grigri_svg, attache_svg,
    "GRIGRI 4",
    "ATTACHE BAR",
    "官方原文：Pear-shaped locking carabiner with unidirectional positioning bar"))
pages.append(page(
    "ATC-Guide",
    "配 Black Diamond PearlLock —— 梨形 HMS",
    atc_svg, pearl_svg,
    "ATC-Guide",
    "PearlLock",
    "官方原文：large rope-bearing surface … or as the brake carabiner with an ATC Guide"))

html = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>保护器配主锁 · 立式拟真图</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#0b0d10;color:#e8e8e4;font-family:"Noto Sans SC","Microsoft YaHei",sans-serif;
     display:flex;flex-direction:column;align-items:center;gap:28px;padding:28px}}
.frame{{width:1080px;background:#fff;color:#17191f;border-radius:14px;overflow:hidden}}
.frame header{{padding:26px 40px 14px}}
.frame .t{{font-size:46px;font-weight:900;letter-spacing:.5px}}
.frame .s{{font-size:22px;color:#ff9a1f;font-weight:800;margin-top:6px}}
.stage{{display:flex;align-items:center;justify-content:center;gap:18px;padding:8px 24px 0}}
.panel{{width:470px;height:600px;background:#f7f8fa;border:1px solid #e4e7ec;border-radius:12px;
        position:relative;overflow:hidden}}
.panel .cap{{position:absolute;top:12px;left:16px;font-size:18px;font-weight:800;color:#6e747c;z-index:2}}
.mid{{font-size:54px;font-weight:900;color:#c9ced6}}
.note{{padding:14px 40px 24px;font-size:17px;color:#6e747c}}
</style></head><body>
{''.join(pages)}
</body></html>"""

with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", os.path.join(OUT, "index.html"), len(html), "bytes")
