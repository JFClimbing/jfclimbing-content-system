import json, datetime as dt
old=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-11-19.json",encoding="utf-8"))
new=json.load(open(r"D:\骄峰运营\data\douyin\dy_works_2026-11-26.json",encoding="utf-8"))
def P(r,k="播放"): 
    v=r["raw"].get(k)
    try: return int(v)
    except: return 0
def tot(d): return sum(P(x) for x in d)
print("== 总盘 ==")
print("11-19: %d 条 / %d 播" % (len(old), tot(old)))
print("11-26: %d 条 / %d 播  (+%d)" % (len(new), tot(new), tot(new)-tot(old)))
print("总赞 %d / 总藏 %d" % (sum(P(x,'点赞') for x in new), sum(P(x,'收藏') for x in new)))
print()
print("== 最近 8 条（按发布日）==")
for r in sorted(new, key=lambda z:(z["date"], z["title"]), reverse=True)[:8]:
    print("%s  %-6s %6d播 %5d赞 %4d藏 %3d评 %3d享  %s" % (
        r["date"], r["raw"]["体裁"], P(r), P(r,"点赞"), P(r,"收藏"), P(r,"评论"), P(r,"分享"), r["title"][:34].replace("\n"," ")))
print()
print("== 播放 TOP10 ==")
for r in sorted(new, key=lambda z:-P(z))[:10]:
    print("%6d播 %5d赞 %4d藏  %s" % (P(r), P(r,"点赞"), P(r,"收藏"), r["title"][:40].replace("\n"," ")))
print()
def rate(r,k): 
    p=P(r)
    return (P(r,k)/p*100) if p else 0
print("== 收藏率 TOP8（>=800 播）==")
for r in sorted([x for x in new if P(x)>=800], key=lambda z:-rate(z,"收藏"))[:8]:
    print("%5.2f%%  %6d播 %4d赞  %s" % (rate(r,"收藏"), P(r), P(r,"点赞"), r["title"][:38].replace("\n"," ")))
print()
vid=[x for x in new if x["raw"]["体裁"]=="视频"]; img=[x for x in new if x["raw"]["体裁"]=="图文"]
print("== 体裁 ==")
for name,g in (("视频",vid),("图文",img)):
    if not g: continue
    ps=sorted(P(x) for x in g)
    print("%s: %d 条 / 总 %d / 中位 %d" % (name, len(g), sum(ps), ps[len(ps)//2]))
