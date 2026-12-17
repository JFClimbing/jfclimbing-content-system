# -*- coding: utf-8 -*-
"""抖音创作者中心首页：抓粉丝数 + 近 7 日账号总览。
用法: python dy_fans.py
输出: data/douyin/creator_home_YYYY-MM-DD.json
字段: fans / likes / plays7 / pass7 / like7 / share7 / comment7 / netfan7 / fans7_prev
"""
import os, re, time, json
from selenium import webdriver
from selenium.webdriver.edge.options import Options

ROOT = r"D:\骄峰运营"
UDD = os.path.join(ROOT, ".auth-edge")
OUT = os.path.join(ROOT, "data", "douyin")


def num(s):
    if s is None:
        return 0
    s = str(s).strip()
    if s.endswith("万"):
        return int(round(float(s[:-1]) * 10000))
    m = re.match(r"^-?\d+(\.\d+)?$", s)
    return int(float(s)) if m else 0


def grab():
    o = Options()
    o.add_argument("--user-data-dir=" + UDD)
    o.add_argument("--disable-blink-features=AutomationControlled")
    o.add_argument("--headless=new")
    o.add_argument("--window-size=1440,1000")
    d = webdriver.Edge(options=o)
    d.set_page_load_timeout(60)
    try:
        d.get("https://creator.douyin.com/creator-micro/home")
        time.sleep(8)
        txt = d.execute_script("return document.body.innerText") or ""
    finally:
        d.quit()
    return txt


def parse(txt):
    def head(label):
        """顶部：标签后紧跟的那个值（可能跨行）"""
        i = txt.find(label)
        if i < 0:
            return None
        m = re.search(r"(-?\d+(?:\.\d+)?万?)", txt[i + len(label):i + len(label) + 20])
        return m.group(1) if m else None

    def overview(label):
        """账号总览区：标签后第一个数字 + 紧跟的「较前7日+X」"""
        i = txt.find("账号总览")
        seg = txt[i:] if i >= 0 else txt
        j = seg.find(label)
        if j < 0:
            return None, None
        rest = seg[j + len(label):]
        v = re.search(r"(-?\d+(?:\.\d+)?万?)", rest)
        delta = re.search(r"较前7日\s*([+-]\d+(?:\.\d+)?万?)", rest[:40])
        return (v.group(1) if v else None), (delta.group(1) if delta else None)

    p_v, p_d = overview("播放量")
    data = {
        "date": time.strftime("%Y-%m-%d"),
        "fans": num(head("粉丝指数")),
        "likes": num(head("获赞")),
        "plays7": num(p_v),
        "plays7_delta": num(p_d),
        "pass7": num(overview("主页访问量")[0]),
        "pass7_delta": num(overview("主页访问量")[1]),
        "like7": num(overview("作品点赞")[0]),
        "share7": num(overview("作品分享")[0]),
        "comment7": num(overview("作品评论")[0]),
        "netfan7": num(overview("净增粉丝")[0]),
        "netfan7_delta": num(overview("净增粉丝")[1]),
    }
    data["fans7_prev"] = data["fans"] - data["netfan7"]
    return data


if __name__ == "__main__":
    txt = grab()
    data = parse(txt)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, f"creator_home_{data['date']}.json")
    json.dump({"metrics": data, "raw": txt[:6000]},
              open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(data, ensure_ascii=False))
    print("→", p)
