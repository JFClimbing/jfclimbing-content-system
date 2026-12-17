# -*- coding: utf-8 -*-
import json, re

def num(s):
    if s is None: return 0
    s=str(s).strip().replace(",", "")
    if s in ("-", "", "—"): return 0
    m=re.match(r"^([\d.]+)\s*(万|w|W|亿)?$", s)
    if not m: return 0
    v=float(m.group(1))
    if m.group(2) in ("万","w","W"): v*=10000
    if m.group(2)=="亿": v*=100000000
    return int(round(v))

d=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-11-18.json",encoding="utf-8"))
rows=[]
for it in d:
    r=it.get("raw") or {}
    rows.append(dict(title=it.get("title","").strip(), play=num(r.get("播放")), like=num(r.get("点赞")),
                     cmt=num(r.get("评论")), share=num(r.get("分享")), fav=num(r.get("收藏")), fans=num(r.get("吸粉量"))))
print("== 总盘 %d 条 ==" % len(rows))
tp=sum(x["play"] for x in rows); tl=sum(x["like"] for x in rows); tf=sum(x["fans"] for x in rows)
tfav=sum(x["fav"] for x in rows)
print("总播放 %d / 总赞 %d / 总藏 %d / 累计吸粉 %d" % (tp,tl,tfav,tf))
plays=sorted(x["play"] for x in rows); print("中位播放 %d" % plays[len(plays)//2])
print()
print("== 播放前 12 ==")
for x in sorted(rows,key=lambda z:-z["play"])[:12]:
    print("%6d  %4d赞 %4d藏 %3d粉  %s" % (x["play"],x["like"],x["fav"],x["fans"],x["title"][:46]))
print()
print("== 最近 6 条（按标题含关键词识别）==")
for x in rows[:6]:
    print("%6d  %4d赞 %4d藏 %3d粉  %s" % (x["play"],x["like"],x["fav"],x["fans"],x["title"][:60]))
print()
print("== 吸粉效率 TOP8（粉/千播）==")
eff=[(x["fans"]/x["play"]*1000, x) for x in rows if x["play"]>=300]
for e,x in sorted(eff,key=lambda z:-z[0])[:8]:
    print("%5.2f  %6d播 %3d粉  %s" % (e,x["play"],x["fans"],x["title"][:46]))
print()
print("== 收藏率 TOP8 ==")
fav=[(x["fav"]/x["play"]*100, x) for x in rows if x["play"]>=300]
for f,x in sorted(fav,key=lambda z:-z[0])[:8]:
    print("%5.2f%%  %6d播 %4d藏  %s" % (f,x["play"],x["fav"],x["title"][:46]))
