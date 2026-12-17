# -*- coding: utf-8 -*-
"""直取 Mammut 图片：Next.js 的 <img src> 带查询串，但主图原始路径可以拼出来。
相对路径形如：/images/<参数>/master/2040-02210-0139_main-grey_172310.jpg
直接访问 https://www.mammut.com/images/master/2040-02210-0139_main-grey_172310.jpg 通常可用。
"""
import urllib.request, os, sys

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")

CANDIDATES = [
    ("mammut_smart_dev.png", [
        "https://www.mammut.com/images/master/2040-02210-0139_main-grey_172310.jpg",
        "https://www.mammut.com/img/master/2040-02210-0139_main-grey_172310.jpg",
        "https://www.mammut.com/media/2040-02210-0139_main-grey_172310.jpg",
        "https://images.mammut.com/master/2040-02210-0139_main-grey_172310.jpg",
    ]),
    ("mammut_smart_package.png", [
        "https://www.mammut.com/images/master/2040-02261-0139_main-grey_225907.jpg",
        "https://www.mammut.com/img/master/2040-02261-0139_main-grey_225907.jpg",
    ]),
]


def try_get(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        "Referer": "https://www.mammut.com/",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    ctype = r.headers.get("Content-Type", "")
    return data, ctype


for name, urls in CANDIDATES:
    ok = False
    for u in urls:
        try:
            data, ctype = try_get(u)
        except Exception as e:
            print("   x", u[-60:], str(e)[:60])
            continue
        if "image" not in ctype or len(data) < 10000:
            print("   x not image", u[-60:], ctype, len(data))
            continue
        p = os.path.join(OUT, name)
        with open(p, "wb") as fh:
            fh.write(data)
        print("   [ok]", name, len(data) // 1024, "KB <-", u)
        ok = True
        break
    if not ok:
        print("   [x] all failed:", name)
print("DONE")
