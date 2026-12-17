# -*- coding: utf-8 -*-
"""第二轮：修正 Mammut / Edelrid / DMM Pivot 的图（第一轮抓错或没抓到）。"""
import sys, os, time, base64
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
  if (!s || s.indexOf('data:') === 0) return;
  var w = im.naturalWidth || 0, h = im.naturalHeight || 0;
  if (w >= 300 && h >= 200) r.push([s, w, h, im.alt || '']);
});
document.querySelectorAll('picture source').forEach(function(se){
  var ss = se.srcset || '';
  if (ss) { var first = ss.split(',')[0].trim().split(' ')[0];
            if (first && first.indexOf('data:') !== 0) r.push([first, 0, 0, 'srcset']); }
});
return r;
"""


def show_urls(f, url, label):
    try:
        f.driver.get(url)
    except Exception:
        pass
    time.sleep(3)
    try:
        f.driver.execute_script("window.scrollTo(0, 1200)")
    except Exception:
        pass
    time.sleep(1.5)
    imgs = f.driver.execute_script(COLLECT_JS) or []
    title = f.driver.title
    print("=" * 72)
    print(label, "| title:", title[:70], "| imgs:", len(imgs))
    for s, w, h, alt in imgs[:14]:
        print("   %4dx%-4d %-28s %s" % (w, h, alt[:26], s[-95:]))
    return imgs


def save(f, src, name):
    b64 = f.driver.execute_async_script(CANVAS_JS, src)
    if not isinstance(b64, str) or b64.startswith("ERR"):
        print("   [x]", name, str(b64)[:80])
        return False
    data = base64.b64decode(b64)
    if len(data) < 8000:
        print("   [x] too small", name, len(data))
        return False
    with open(os.path.join(OUT, name), "wb") as fh:
        fh.write(data)
    print("   [ok]", name, len(data) // 1024, "KB")
    return True


with Fx() as f:
    f.driver.set_page_load_timeout(45)
    f.driver.set_script_timeout(60)

    # ---- Mammut: 先看真实 URL 是否 404
    for u in ["https://www.mammut.com/us/en/products/2040-0/smart-2-0",
              "https://www.mammut.com/us/en/products/2040-01490/smart-2-0",
              "https://www.mammut.com/us/en/products/2040-0",
              "https://www.mammut.com/us/en/category/5877/belay-devices"]:
        show_urls(f, u, "MAMMUT " + u.split("/products/")[-1])

    # ---- Edelrid PINCH 产品页（真实路径待确认）
    for u in ["https://www.edelrid.com/int-en/sport/belay-devices/pinch/",
              "https://www.edelrid.com/int-en/sport/belay-devices/",
              "https://www.edelrid.com/int-en/sport/carabiners/kiwi-3lock/",
              "https://www.edelrid.com/int-en/sport/carabiners/"]:
        show_urls(f, u, "EDELRID " + u.replace("https://www.edelrid.com", ""))

    # ---- DMM Pivot 套装真实 slug
    for u in ["https://dmmwales.com/products/pivot-phantom-hms-set",
              "https://dmmwales.com/collections/belay",
              "https://dmmwales.com/collections/locking-carabiners"]:
        show_urls(f, u, "DMM " + u.replace("https://dmmwales.com", ""))
