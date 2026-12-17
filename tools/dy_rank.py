# -*- coding: utf-8 -*-
import json, re
def num(s):
    if s is None: return 0
    s=str(s).strip().replace(",", "")
    if s in ("-","","—"): return 0
    m=re.match(r"^([\d.]+)\s*(万|w|W|亿)?$", s)
    if not m: return 0
    v=float(m.group(1))
    if m.group(2) in ("万","w","W"): v*=10000
    if m.group(2)=="亿": v*=100000000
    return int(round(v))
d=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-11-19.json",encoding="utf-8"))
rows=[]
for it in d:
    r=it.get("raw") or {}
    rows.append((it.get("title","").strip(), num(r.get("播放")), num(r.get("点赞")), num(r.get("收藏")), num(r.get("分享")), num(r.get("吸粉量"))))
# 按吸粉效率排序（粉/千播）
print("== 吸粉效率 TOP8（粉/千播）==")
eff=[(x[5]/x[1]*1000, x) for x in rows if x[1]>=300]
for e,x in sorted(eff,key=lambda z:-z[0])[:8]:
    print("%5.2f  %6d播 %3d粉  收藏率%4.2f%%  %s" % (e,x[1],x[5],x[3]/max(x[1],1)*100,x[0][:38]))
print()
print("== 全账号平均 = %.2f 粉/千播 ==" % (sum(x[5] for x in rows)/sum(x[1] for x in rows)*1000))
print()
print("== 播放 TOP6 ==")
for x in sorted(rows,key=lambda z:-z[1])[:6]:
    print("%7d  %4d赞 %3d粉  %s" % (x[1],x[2],x[5],x[0][:40]))
print()
print("== 播放 BOTTOM6 ==")
for x in sorted(rows,key=lambda z:z[1])[:6]:
    print("%7d  %4d赞 %3d粉  %s" % (x[1],x[2],x[5],x[0][:40]))
