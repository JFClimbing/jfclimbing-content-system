import json
d=json.load(open(r"D:\骄峰运营\data\xiaohongshu\xhs_notes_2026-11-12.json",encoding="utf-8"))
tot=sum(x["views"] for x in d); likes=sum(x["likes"] for x in d); col=sum(x["collects"] for x in d)
print("小红书 %d 篇 / 浏览 %d / 赞 %d / 藏 %d" % (len(d), tot, likes, col))
print()
print("== 浏览 TOP10 ==")
for x in sorted(d,key=lambda z:-z["views"])[:10]:
    print("%7d  %4d赞 %4d藏  %s" % (x["views"],x["likes"],x["collects"],x["title"][:40]))
print()
print("== 本月（11 月）笔记 ==")
nov=[x for x in d if "2026-11" in (x.get("card_text") or "")]
for x in sorted(nov,key=lambda z:-z["views"]):
    print("%7d  %4d赞 %4d藏  %s" % (x["views"],x["likes"],x["collects"],x["title"][:40]))
