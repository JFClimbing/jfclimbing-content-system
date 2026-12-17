# -*- coding: utf-8 -*-
import json, re, os
from datetime import date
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
def dd(f):
    y,m,d=f[9:-5].split("-"); return date(int(y),int(m),int(d))
files=sorted([f for f in os.listdir(D) if re.match(r"dy_works_\d{4}-\d{2}-\d{2}\.json$", f)], key=dd)
snaps=[]
for f in files:
    d=json.load(open(os.path.join(D,f),encoding="utf-8"))
    rows={}
    for it in d:
        r=it.get("raw") or {}
        rows[it.get("title","").strip()]={"p":num(r.get("播放")),"fan":num(r.get("吸粉量"))}
    snaps.append((dd(f), len(rows), sum(v["p"] for v in rows.values()), sum(v["fan"] for v in rows.values()), rows))
print("== 每日新增播放 / 新增吸粉（按快照差）==")
print("日期        天数  新增播放  日均    新增粉  日均")
prev=None
for s in snaps:
    if prev:
        days=(s[0]-prev[0]).days
        if days<=0: continue
        dp=s[2]-prev[2]; dfan=s[3]-prev[3]
        print("%s  %4d  %+7d  %6.0f  %+6d  %5.1f" % (s[0], days, dp, dp/days, dfan, dfan/days))
    prev=s
print()
last=snaps[-1]; first_oct=[s for s in snaps if s[0]==date(2026,10,1)]
print("== 效率对比 ==")
print("9月中: %d播 / %d粉 = %.2f 粉/千播" % (snaps[0][2], snaps[0][3], snaps[0][3]/snaps[0][2]*1000))
print("10-01: %d播 / %d粉 = %.2f 粉/千播" % (first_oct[0][2], first_oct[0][3], first_oct[0][3]/first_oct[0][2]*1000))
print("现在 : %d播 / %d粉 = %.2f 粉/千播" % (last[2], last[3], last[3]/last[2]*1000))
