import json
cur=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-12-06.json",encoding="utf-8"))
prev=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-12-05.json",encoding="utf-8"))
def g(r,k):
    try: return int(r["raw"].get(k,0))
    except: return 0
def gid(r): return r["raw"].get("aweme_id")
pm={gid(r):r for r in prev}
print("== 新增作品 ==")
for r in cur:
    if gid(r) not in pm:
        print(r["date"], r["raw"]["体裁"], g(r,"播放"), r["title"][:44].replace("\n"," "))
print()
print("== 近 48h 增量 TOP8 ==")
d=[]
for r in cur:
    p=pm.get(gid(r))
    if p: d.append((g(r,"播放")-g(p,"播放"), r))
for delta,r in sorted(d, key=lambda z:-z[0])[:8]:
    print("+%5d → %6d  %s  %s" % (delta, g(r,"播放"), r["date"], r["title"][:34].replace("\n"," ")))
print()
print("== 近 8 条（按日期）==")
for r in sorted(cur, key=lambda z:z["date"], reverse=True)[:8]:
    print("%s | %5d播 | 赞%4d 藏%3d | 藏%.2f%% | %s" % (r["date"], g(r,"播放"), g(r,"点赞"), g(r,"收藏"),
        (g(r,"收藏")/g(r,"播放")*100 if g(r,"播放") else 0), r["title"][:32].replace("\n"," ")))
