# -*- coding: utf-8 -*-
import json, re, os, datetime
D=r"D:\骄峰运营\data\douyin"
def num(s):
    if s is None: return 0
    s=str(s).strip().replace(",", "")
    if s in ("-","","\u2014"): return 0
    m=re.match(r"^([\d.]+)\s*(\u4e07|w|W|\u4ebf)?$", s)
    if not m: return 0
    v=float(m.group(1))
    if m.group(2) in ("\u4e07","w","W"): v*=10000
    if m.group(2)=="\u4ebf": v*=100000000
    return int(round(v))
files=sorted([f for f in os.listdir(D) if re.match(r"dy_works_\d{4}-\d{2}-\d{2}\.json$", f)])
print("快照文件:", len(files))
snaps=[]
for f in files:
    d=json.load(open(os.path.join(D,f),encoding="utf-8"))
    rows={}
    for it in d:
        r=it.get("raw") or {}
        rows[it.get("title","").strip()]={"p":num(r.get("播放")),"l":num(r.get("点赞")),"c":num(r.get("收藏")),"fan":num(r.get("吸粉量"))}
    tot=sum(v["p"] for v in rows.values())
    snaps.append((f[9:-5], len(rows), tot, rows))
for s in snaps:
    print("%s  %2d条  播放 %7d" % (s[0], s[1], s[2]))
print()
# 最近两次快照逐条对比（用近似标题匹配）
last=snaps[-1]; prev=snaps[-2]
print("== %s → %s 逐条增量 TOP12 ==" % (prev[0], last[0]))
deltas=[]
for t,v in last[3].items():
    pv=prev[3].get(t)
    if pv: deltas.append((v["p"]-pv["p"], t, v["p"]))
    else: deltas.append((None, t, v["p"]))
for d,t,p in sorted([x for x in deltas if x[0] is not None], key=lambda z:-z[0])[:12]:
    print("%+6d  → %6d  %s" % (d,p,t[:44]))
print()
new=[x for x in deltas if x[0] is None]
if new:
    print("== 新增条目 ==")
    for d,t,p in new: print("  新  %6d  %s" % (p,t[:44]))
