#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""给 blog 补 SEO 头 + 两篇长尾文章（头盔 / 装备基础），并更新首页列表。

一次运行即可重复执行（幂等：已有 <!--seo--> 标记则替换）。
"""
from __future__ import annotations

import json
import pathlib
import re

ROOT = pathlib.Path(r"D:\骄峰运营\blog")
SITE = "骄峰 · 攀岩笔记"

PAGES = {
    "index.html": dict(
        title="骄峰 · 攀岩笔记｜顶绳、先锋、结组的系统笔记",
        desc="阳朔攀岩者的技术笔记：一期讲一个技术点，装备、打结、建站、上绳、保护、下降，写给第一次上岩壁的人。",
        typ="website",
        ld={"@context": "https://schema.org", "@type": "WebSite", "name": SITE,
            "description": "一期一个技术点的攀岩技术笔记", "inLanguage": "zh-CN",
            "author": {"@type": "Person", "name": "骄峰", "jobTitle": "攀岩者"}},
    ),
    "plan.html": dict(
        title="写作计划｜顶绳 11 篇 → 先锋 8 篇 → 结组 8 篇 · 骄峰",
        desc="接下来写什么、什么时候发：顶绳系统 11 篇、先锋季 8 篇、结组季 8 篇，以及线下体验与技术分享的安排。",
        typ="website",
        ld={"@context": "https://schema.org", "@type": "CollectionPage",
            "name": "写作计划", "inLanguage": "zh-CN"},
    ),
    "case.html": dict(
        title="案例：把攀岩内容做成一套看得懂的视觉系统 · 骄峰",
        desc="一次完整的视觉升级案例：调研、诊断、决策、效果与规范，解释为什么这样排版、这样配色、这样选字体。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "Article",
            "headline": "把「野攀从0到结组」做成一套看得懂的视觉系统",
            "author": {"@type": "Person", "name": "骄峰"}, "inLanguage": "zh-CN",
            "datePublished": "2026-10-26"},
    ),
    "posts/fig8-vs-bowline.html": dict(
        title="八字结和布林结，为什么官方只推一个 · 骄峰",
        desc="八字结与布林结都能把绳连到身上，官方为什么只推荐八字结？差别不在强度，在好不好打、好不好检查、好不好解。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "BlogPosting",
            "headline": "八字结和布林结，为什么官方只推一个",
            "datePublished": "2026-10-26", "author": {"@type": "Person", "name": "骄峰"},
            "inLanguage": "zh-CN"},
    ),
    "posts/kuagua-anchor.html": dict(
        title="两把快挂也能做顶站：快挂站四步做法与缺点 · 骄峰",
        desc="快挂建站是最快的顶站做法：两把快挂挂两个挂片、主绳穿过、锁门相对，只做预均衡。四步做法、优点与要命的杠杆风险。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "BlogPosting",
            "headline": "两把快挂，也能做一个顶站",
            "datePublished": "2026-10-22", "author": {"@type": "Person", "name": "骄峰"},
            "inLanguage": "zh-CN"},
    ),
    "posts/belay-five.html": dict(
        title="保护不是抓紧绳，是五个拍子：提压握换握扶 · 骄峰",
        desc="顶绳保护的五步法：提、压、握、换握、扶。五拍只为一件事——换手那一下，制动端不离开手。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "BlogPosting",
            "headline": "保护不是抓紧绳，是五个拍子",
            "datePublished": "2026-10-18", "author": {"@type": "Person", "name": "骄峰"},
            "inLanguage": "zh-CN"},
    ),
    "posts/helmets.html": dict(
        title="攀岩头盔怎么选：三类、四个维度、一张检查表 · 骄峰",
        desc="攀岩头盔分硬壳、泡沫、混合三类，选购看保护范围、重量、通风、佩戴；附价位区间、检查表与「先别买的三种情况」。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "BlogPosting",
            "headline": "攀岩头盔怎么选：三类、四个维度、一张检查表",
            "datePublished": "2026-10-28", "author": {"@type": "Person", "name": "骄峰"},
            "inLanguage": "zh-CN"},
    ),
    "posts/gear-basics.html": dict(
        title="攀岩装备基础篇：8 类装备一张表看完（价位 + 怎么挑） · 骄峰",
        desc="头盔、安全带、攀岩鞋、保护器、主锁、快挂、扁带、辅绳：8 类装备的作用、常见价位、新手怎么挑、最常见的坑，一张表看完。",
        typ="article",
        ld={"@context": "https://schema.org", "@type": "BlogPosting",
            "headline": "攀岩装备基础篇：8 类装备一张表看完",
            "datePublished": "2026-10-28", "author": {"@type": "Person", "name": "骄峰"},
            "inLanguage": "zh-CN"},
    ),
}


def head_block(meta: dict) -> str:
    ld = json.dumps(meta["ld"], ensure_ascii=False, separators=(",", ":"))
    return (
        "<!--seo-->"
        f'<meta name="description" content="{meta["desc"]}">\n'
        f'<meta property="og:type" content="{meta["typ"]}">\n'
        f'<meta property="og:title" content="{meta["title"]}">\n'
        f'<meta property="og:description" content="{meta["desc"]}">\n'
        '<meta property="og:locale" content="zh_CN">\n'
        f'<meta name="twitter:card" content="summary">\n'
        f'<meta name="twitter:title" content="{meta["title"]}">\n'
        f'<meta name="twitter:description" content="{meta["desc"]}">\n'
        f'<script type="application/ld+json">{ld}</script>\n'
        "<!--/seo-->"
    )


def inject_head(path: pathlib.Path, meta: dict) -> None:
    s = path.read_text(encoding="utf-8")
    s = re.sub(r"<!--seo-->.*?<!--/seo-->", "", s, flags=re.S)
    s = re.sub(r"<title>.*?</title>", f'<title>{meta["title"]}</title>', s, count=1, flags=re.S)
    s = s.replace("</head>", head_block(meta) + "\n</head>", 1)
    path.write_text(s, encoding="utf-8")


POST_HEAD = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../css/style.css">
</head>
<body>
<header class="nav-wrap">
  <div class="container nav">
    <a class="brand" href="../index.html">骄峰<span>.</span></a>
    <a class="link" href="../index.html#posts">文章</a>
    <a class="link" href="../index.html#series">系列</a>
    <a class="link" href="../index.html#about">关于</a>
    <a class="link" href="../plan.html">写作计划</a>
    <div class="right"><a class="btn ghost" href="../index.html#contact">联系我</a></div>
  </div>
</header>
<main class="container">
  <article class="prose">
    <a class="back" href="../index.html">← 返回文章</a>
    <div class="kicker">{kicker}</div>
    <h1>{h1}</h1>
    <div class="meta"><span>{date}</span><span>{mins} 分钟</span><span>骄峰</span></div>
"""

POST_TAIL = """
    <div class="end">本文是技术分享，不替代现场指导。装备与操作请在有资质的教练或老手面前确认。</div>
  </article>
</main>
<footer class="footer"><div class="container"><span>© 2026 骄峰 · 攀岩笔记</span><span>内容可转载，署名 + 不改技术表述</span></div></footer>
<script src="../js/main.js"></script>
</body>
</html>
"""

HELMETS = POST_HEAD.format(
    title="攀岩头盔怎么选：三类、四个维度、一张检查表 · 骄峰",
    kicker="装备 · 长尾指南", h1="攀岩头盔怎么选：三类、四个维度、一张检查表",
    date="2026.10.28", mins="5",
) + """
    <p>头盔是攀岩里唯一「你不戴也不会立刻出问题、出了事却可能改命」的装备。但市面上的头盔从两百到九百多，差别到底在哪？这篇只讲三件事：分几类、看哪四个点、怎么检查。</p>

    <h2>先分三类，不用背型号</h2>
    <div class="table-wrap">
    <table class="compare">
      <thead><tr><th>类型</th><th>结构</th><th>优点</th><th>缺点</th><th>适合谁</th></tr></thead>
      <tbody>
        <tr><td><b>硬壳</b></td><td>ABS/PC 外壳 + 泡沫内衬</td><td>抗穿刺、耐用、便宜</td><td>重、闷、体积大</td><td>第一次上岩壁、岩场借还、多段线路</td></tr>
        <tr><td><b>泡沫（EPS）</b></td><td>一体发泡，无硬壳</td><td>轻、通风、贴合好</td><td>怕尖锐撞击、怕压</td><td>运动攀为主、在意重量</td></tr>
        <tr><td><b>混合</b></td><td>硬壳 + 泡沫分区</td><td>兼顾轻与抗穿刺</td><td>价格最高</td><td>长期爬、想一步到位</td></tr>
      </tbody>
    </table>
    </div>

    <h2>四个维度，按顺序看</h2>
    <ol>
      <li><b>保护范围</b>：后脑覆盖是否够低、侧面是否包住太阳穴。同价位优先选覆盖大的。</li>
      <li><b>重量</b>：300g 以内算轻，400g 以上长时间戴会明显累。</li>
      <li><b>通风</b>：通风孔多不等于凉，关键是孔是否形成前后对流。</li>
      <li><b>佩戴</b>：头围旋钮、下巴带、是否压眼镜腿；戴上转头不晃、不夹太阳穴才算合。</li>
    </ol>

    <h2>价位大概分四档</h2>
    <div class="table-wrap">
    <table class="compare">
      <thead><tr><th>价位（参考）</th><th>能买到什么</th><th>新手要不要</th></tr></thead>
      <tbody>
        <tr><td>200–300 元</td><td>入门硬壳，覆盖基本够</td><td>要，先用起来</td></tr>
        <tr><td>300–500 元</td><td>轻量硬壳 / 入门泡沫</td><td>推荐</td></tr>
        <tr><td>500–700 元</td><td>混合结构、通风更好</td><td>爬得勤再上</td></tr>
        <tr><td>700 元以上</td><td>专业轻量与特殊用途</td><td>不必急</td></tr>
      </tbody>
    </table>
    </div>
    <p>价格为大致区间，不写具体型号——型号更新快，判断方法不会过时。</p>

    <h2>一张检查表（拿到手就做）</h2>
    <ul>
      <li>戴正后，前后左右各摇一下：头盔不跟着头晃，也不移位。</li>
      <li>下巴带扣好，能塞进一根手指，低头不会掉。</li>
      <li>内衬没有裂纹、泡沫没有压扁、卡扣没有裂口。</li>
      <li>受过一次真正的撞击 → 退役。泡沫的伤肉眼看不出来。</li>
    </ul>

    <h2>先别买的三种情况</h2>
    <p>① 只在室内顶绳、且岩馆有公用头盔——可以先借；② 一年爬不到五次——先借再买；③ 想用它替代「注意落石」——头盔防的是砸，不是让你站在落石区。</p>

    <blockquote>头盔和「跟教练」不冲突：两者都要。第一次上岩壁，戴好头盔，再让教练检查你的安全带和绳结。</blockquote>
""" + POST_TAIL

GEAR = POST_HEAD.format(
    title="攀岩装备基础篇：8 类装备一张表看完（价位 + 怎么挑） · 骄峰",
    kicker="装备 · 总览", h1="攀岩装备基础篇：8 类装备一张表看完",
    date="2026.10.28", mins="6",
) + """
    <p>第一次买装备，最容易犯的错是「先买齐」。正确的顺序是：先买贴身的东西，其他的借、租、等确定要长期爬了再说。</p>
    <p>下面这张表把 8 类基础装备放在一起：它干什么、大概多少钱、新手怎么挑、最常见的坑。</p>

    <h2>8 类装备总览</h2>
    <div class="table-wrap">
    <table class="compare">
      <thead><tr><th>装备</th><th>干什么</th><th>价位（参考）</th><th>新手怎么挑</th><th>最常见的坑</th></tr></thead>
      <tbody>
        <tr><td><b>头盔</b></td><td>防护落石与撞击</td><td>200–700</td><td>覆盖够、戴着不晃</td><td>受过撞击还继续用</td></tr>
        <tr><td><b>安全带</b></td><td>把身体连到绳上</td><td>300–700</td><td>腰腿能调、腿环不勒</td><td>只调腰不调腿，悬吊时后仰</td></tr>
        <tr><td><b>攀岩鞋</b></td><td>脚上摩擦与踩点</td><td>300–800</td><td>紧但不痛，脚趾微弯</td><td>买大一码「舒服」</td></tr>
        <tr><td><b>保护器</b></td><td>控绳、制动</td><td>150–600</td><td>先管式，熟了再辅助制动</td><td>以为辅助制动就万无一失</td></tr>
        <tr><td><b>主锁</b></td><td>连接受力件</td><td>60–150</td><td>丝门/直门都行，锁门顺畅</td><td>锁门未锁、横向受力</td></tr>
        <tr><td><b>快挂</b></td><td>绳与挂片的连接</td><td>80–200 / 把</td><td>12cm 左右通用</td><td>锁门方向装反</td></tr>
        <tr><td><b>扁带</b></td><td>建站、延长、临时连接</td><td>40–120</td><td>120cm 成型扁带最常用</td><td>长度固定，方向一变就偏</td></tr>
        <tr><td><b>辅绳</b></td><td>建站、备份、可调</td><td>10–20 / 米</td><td>6–7mm，够打两个结</td><td>结多、湿了难解</td></tr>
      </tbody>
    </table>
    </div>

    <h2>买之前先想清楚两件事</h2>
    <p><b>一、你爬的是顶绳还是先锋。</b>顶绳装备少一半；先锋要快挂、要绳、要会挂绳。别为「以后可能」先买。</p>
    <p><b>二、你一年爬几次。</b>少于五次：全借；五到二十次：先买鞋和安全带；二十次以上：再考虑绳与保护器。</p>

    <h2>三个不省钱的地方</h2>
    <ul>
      <li><b>绳与保护器</b>：这两个直接决定坠落时会发生什么，不要二手，不要来源不明。</li>
      <li><b>安全带</b>：不合身的安全带在悬吊时会让你后仰、勒腿，影响判断。</li>
      <li><b>头盔</b>：撞击一次就退役，别买来路不明的旧货。</li>
    </ul>

    <h2>三个可以省的地方</h2>
    <ul>
      <li><b>粉袋</b>：布袋即可，贵的是粉不是袋。</li>
      <li><b>鞋</b>：入门款足够，技术比鞋重要。</li>
      <li><b>快挂</b>：先买 8–10 把通用的，别一上来买一堆特殊长度。</li>
    </ul>

    <blockquote>装备只能降低风险，不能消除风险。第一次上岩壁，装备齐全 ≠ 可以自己上——先跟教练把流程走一遍。</blockquote>
""" + POST_TAIL

LIST_ITEMS = """
        <a class="post-item" href="posts/helmets.html">
          <div class="pi-date">2026.10.28</div>
          <div class="pi-body">
            <div class="pi-series">装备 · 长尾指南</div>
            <h3>攀岩头盔怎么选：三类、四个维度、一张检查表</h3>
            <p>硬壳、泡沫、混合怎么选？价位分四档，附「拿到手就做」的检查表。</p>
          </div>
        </a>

        <a class="post-item" href="posts/gear-basics.html">
          <div class="pi-date">2026.10.28</div>
          <div class="pi-body">
            <div class="pi-series">装备 · 总览</div>
            <h3>攀岩装备基础篇：8 类装备一张表看完</h3>
            <p>头盔、安全带、鞋、保护器、主锁、快挂、扁带、辅绳：价位、怎么挑、最常见的坑。</p>
          </div>
        </a>
"""


def main():
    (ROOT / "posts").mkdir(exist_ok=True)
    (ROOT / "posts" / "helmets.html").write_text(HELMETS, encoding="utf-8")
    (ROOT / "posts" / "gear-basics.html").write_text(GEAR, encoding="utf-8")

    for rel, meta in PAGES.items():
        p = ROOT / rel
        if p.exists():
            inject_head(p, meta)

    idx = ROOT / "index.html"
    s = idx.read_text(encoding="utf-8")
    if "posts/helmets.html" not in s:
        s = s.replace('<div class="post-list">', '<div class="post-list">' + LIST_ITEMS, 1)
    s = s.replace("已更新 3 篇（03/11）", "已更新 3 篇（03/11）")
    idx.write_text(s, encoding="utf-8")

    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n", encoding="utf-8")
    print("done")


if __name__ == "__main__":
    main()
