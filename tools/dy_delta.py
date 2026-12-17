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
def load(p):
    d=json.load(open(p,encoding="utf-8")); out=[]
    for it in d:
        r=it.get("raw") or {}
        out.append(dict(t=it.get("title","").strip(), p=num(r.get("播放")), l=num(r.get("点赞")),
                        c=num(r.get("评论")), s=num(r.get("分享")), f=num(r.get("收藏")), fan=num(r.get("吸粉量"))))
    return out
cur=load(r"D:\骄峰运营\data\douyin\dy_works_2026-11-19.json")
prev=load(r"D:\骄峰运营\data\douyin\dy_works_2026-11-18.json")
print("39条? now %d  prev %d" % (len(cur), len(prev)))
pm={x["t"]:x for x in prev}
print()
print("== 近 24h 增量（按播放增长排序）==")
rows=[]
for x in cur:
    o=pm.get(x["t"])
    d = x["p"]-(o["p"] if o else 0)
    rows.append((d,x,o))
for d,x,o in sorted(rows,key=lambda z:-z[0])[:12]:
    print("%+6d  now %6d  %s" % (d,x["p"],x["t"][:44]))
print()
tp=sum(x["p"] for x in cur); tl=sum(x["l"] for x in cur); tf=sum(x["fan"] for x in cur); tfav=sum(x["f"] for x in cur)
pp=sum(x["p"] for x in prev); pl=sum(x["l"] for x in prev); pf=sum(x["fan"] for x in prev)
print("总盘: 播放 %d (+%d) / 赞 %d (+%d) / 藏 %d / 粉 %d (+%d)" % (tp,tp-pp,tl,tl-pl,tfav,tf,tf-pf))
pl_s=sorted(x["p"] for x in cur); print("中位播放 %d" % pl_s[len(pl_s)//2])
