# -*- coding: utf-8 -*-
"""为 6 个指定组合补抓图片：保护器 + 推荐主锁。

抓图规则（踩过的坑都写在注释里）：
- Petzl：图片 URL 必须带 /dw/image/v2/BLQG_PRD/ 前缀且要有 cookie，
  直接 curl 一律 404；只能页面内 new Image()+canvas 取像素。
- 同步 XHR 不能设 responseType（会 InvalidAccessError），所以走 canvas。
- 锁产品页只有「相关产品」轮播，抓不到单件锁图时，退回到页面 img 里
  按文件名关键字过滤。
"""
import sys, os, time, base64, json
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
os.makedirs(OUT, exist_ok=True)

CANVAS_JS = r"""
var done = arguments[arguments.length - 1];
var src = arguments[0];
var img = new Image();
img.crossOrigin = 'anonymous';
img.onload = function(){
  try {
    var c = document.createElement('canvas');
    c.width = img.naturalWidth; c.height = img.naturalHeight;
    c.getContext('2d').drawImage(img, 0, 0);
    done(c.toDataURL('image/png').split(',')[1]);
  } catch(e) { done('ERR canvas ' + e.message); }
};
img.onerror = function(){ done('ERR load'); };
img.src = src;
"""

COLLECT_JS = r"""
var r = [];
document.querySelectorAll('img').forEach(function(im){
  var s = im.currentSrc || im.src || '';
  var w = im.naturalWidth || 0, h = im.naturalHeight || 0;
  if (w >= 350 && h >= 250) r.push([s, w, h, im.alt || '']);
});
document.querySelectorAll('picture source').forEach(function(se){
  var ss = se.srcset || '';
  if (ss) { var first = ss.split(',')[0].trim().split(' ')[0];
            if (first) r.push([first, 0, 0, 'srcset']); }
});
return r;
"""


def grab(f, url, want_keywords, save_as, prefer_w=None):
    """打开页面，挑一张图存下来。want_keywords 命中的优先。"""
    try:
        f.driver.get(url)
    except Exception:
        pass  # 有些站首页加载慢会 timeout，但 DOM 已可用
    time.sleep(2.5)
    try:
        f.driver.execute_script("window.scrollTo(0, 900)")
    except Exception:
        pass
    time.sleep(1.2)
    imgs = f.driver.execute_script(COLLECT_JS) or []
    if not imgs:
        print("   [x] 0 张图（页面可能没渲染出来）")
        return None

    def score(item):
        s, w, h, alt = item
        low = (s + " " + alt).lower()
        hit = any(k.lower() in low for k in want_keywords)
        big = 1 if (w or 0) >= 700 else 0
        near = 1 if (prefer_w and w and abs(w - prefer_w) < 200) else 0
        return (hit, big, near, w or 0)

    imgs.sort(key=score, reverse=True)
    for s, w, h, alt in imgs[:6]:
        b64 = f.driver.execute_async_script(CANVAS_JS, s)
        if not isinstance(b64, str) or b64.startswith("ERR"):
            continue
        data = base64.b64decode(b64)
        if len(data) < 8000:
            continue
        p = os.path.join(OUT, save_as)
        with open(p, "wb") as fh:
            fh.write(data)
        print("   [ok]", save_as, len(data) // 1024, "KB  <-", s[:110])
        return p
    print("   [x] 候选图都取不到：", [i[0][:70] for i in imgs[:3]])
    return None


TASKS = [
    # (保护器页, 关键词, 存名)
    ("https://www.petzl.com/us/en/sport/products/belay-devices-with-cam-assisted-blocking/grigri/GRIGRI_SPO_a2mw0000002a0uIAAQ.html",
     ["GRIGRI-focus", "GRIGRI_LowRes", "grigri"], "petzl_grigri4_dev.png"),
    ("https://www.petzl.com/us/en/sport/products/belay-rappel-devices/reverso/REVERSO_SPO_a2mw0000002a0uXAAQ.html",
     ["REVERSO-focus", "REVERSO_LowRes", "reverso"], "petzl_reverso_dev.png"),
    # 推荐锁页（Petzl 主锁清单页里有单件图）
    ("https://www.petzl.com/us/en/sport/products/carabiners-quickdraws-slings/locking-carabiners",
     ["ATTACHE", "attache"], "petzl_attache_bar_lock.png"),
    ("https://www.petzl.com/us/en/sport/products/carabiners-quickdraws-slings/locking-carabiners",
     ["Am'D", "AMD", "am'd"], "petzl_amd_lock.png"),
    # Mammut
    ("https://www.mammut.com/us/en/products/2040-0/smart-2-0",
     ["smart"], "mammut_smart_dev.png"),
    ("https://www.mammut.com/us/en/search?q=Smart%20HMS",
     ["smart-hms", "smarthms", "smart hms"], "mammut_smarthms_lock.png"),
    # Edelrid PINCH
    ("https://www.edelrid.com/int-en/sport/belay-devices/pinch",
     ["pinch"], "edelrid_pinch_dev.png"),
    ("https://www.edelrid.com/int-en/sport/carabiners/kiwi-triple-lock",
     ["kiwi"], "edelrid_kiwi_lock.png"),
    # DMM Pivot 套装与 Phantom HMS
    ("https://dmmwales.com/products/pivot-phantom-hms-set",
     ["pivot"], "dmm_pivot_set.png"),
    ("https://dmmwales.com/products/phantom-hms",
     ["phantom"], "dmm_phantomhms_lock.png"),
    # BD ATC-Guide + PearLock（Shopify 直链稳定）
    ("https://www.blackdiamondequipment.com/products/atc-guide-belay-rappel-device",
     ["atc"], "bd_atcguide_dev.png"),
    ("https://www.blackdiamondequipment.com/products/pearlock-screwgate-carabiner",
     ["pearlock"], "bd_pearlock_lock.png"),
]

if __name__ == "__main__":
    with Fx() as f:
        f.driver.set_page_load_timeout(45)
        f.driver.set_script_timeout(60)
        for url, keys, name in TASKS:
            print("=" * 70)
            print(name)
            try:
                grab(f, url, keys, name)
            except Exception as e:
                print("   [x] 异常", str(e)[:120])
    print("\nDONE ->", OUT)
