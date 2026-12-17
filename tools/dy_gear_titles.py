# -*- coding: utf-8 -*-
import json, re
def num(s):
    if s is None: return 0
    s=str(s).strip().replace(",", "")
    if s in ("-","","\u2014"): return 0
    m=re.match(r"^([\d.]+)\s*(\u4e07|w|W)?$", s)
    if not m: return 0
    v=float(m.group(1))
    if m.group(2): v*=10000
    return int(round(v))
d=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-11-19.json",encoding="utf-8"))
rows=[]
for it in d:
    r=it.get("raw") or {}
    rows.append((it.get("title","").strip(), num(r.get("播放")), num(r.get("点赞")), num(r.get("收藏")), num(r.get("吸粉量"))))
# 按标题长度/是否带搜索词粗分：只看装备/预算/省钱相关
print("== 与“装备/预算/省钱/买”相关的已有作品 ==")
for t,p,l,c,f in sorted(rows,key=lambda z:-z[1]):
    if any(k in t for k in ["装备","预算","省钱","买","选","六件套","四件","穷","便宜","第一双","入门"]):
        print("%7d播 %4d赞 %4d藏 %3d粉  %s" % (p,l,c,f,t[:52]))
print()
print("== 全部 39 条标题（按播放降序）==")
for t,p,l,c,f in sorted(rows,key=lambda z:-z[1]):
    print("%7d  %s" % (p,t[:56]))
