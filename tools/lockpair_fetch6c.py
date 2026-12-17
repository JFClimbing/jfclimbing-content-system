# -*- coding: utf-8 -*-
"""最后一轮：只补 Mammut Smart 2.0 / Smart HMS / Edelrid PINCH / Kiwi。
Mammut 的图是 Next.js 懒加载，必须等 naturalWidth 真的起来再取。"""
import sys, os, time, base64
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
os.makedirs(OUT, exist_ok=True)

WAIT_JS = r"""
var t0 = Date.now();
while (Date.now() - t0 < 12000) {
  var n = 0;
  document.querySelectorAll('img').forEach(function(im){ if (im.naturalWidth >= 400) n++; });
  if (n >= 2) return n;
}
return -1;
"""

LIST_JS = r"""
var r=[];
document.querySelectorAll('img').forEach(function(im){
  var s=im.currentSrc||im.src||'';
  if(!s||s.indexOf('data:')===0) return;
  r.push([s, im.naturalWidth||0, im.naturalHeight||0, im.alt||'']);
});
return r;
"""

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
  } catch(e) { done('ERR ' + e.message); }
};
img.onerror = function(){ done('ERR load'); };
img.src = src;
"""


def grab(f, url, name, keys, skip):
    print("=" * 70)
    print(name, "<-", url[:90])
    try:
        f.driver.get(url)
    except Exception:
        pass
    time.sleep(2.5)
    try:
        f.driver.execute_script("window.scrollTo(0, 700)")
    except Exception:
        pass
    time.sleep(1.5)
    n = f.driver.execute_script(WAIT_JS)
    imgs = f.driver.execute_script(LIST_JS) or []
    good = [i for i in imgs if i[1] >= 300 and i[2] >= 200]
    print("   title:", f.driver.title[:55], "| 大图:", len(good), "/", len(imgs), "| wait:", n)
    for s, w, h, alt in good[:8]:
        print("      %4dx%-4d %s" % (w, h, s[-85:]))
    if not good:
        return False

    def sc(it):
        s, w, h, alt = it
        low = (s + " " + alt).lower()
        bad = any(x in low for x in skip)
        hit = any(k in low for k in keys)
        return (-1 if bad else 0, 1 if hit else 0, w)

    good.sort(key=sc, reverse=True)
    for s, w, h, alt in good[:4]:
        b64 = f.driver.execute_async_script(CANVAS_JS, s)
        if not isinstance(b64, str) or b64.startswith("ERR"):
            continue
        data = base64.b64decode(b64)
        if len(data) < 8000:
            continue
        with open(os.path.join(OUT, name), "wb") as fh:
            fh.write(data)
        print("   [ok]", name, len(data) // 1024, "KB")
        return True
    print("   [x] 全部失败")
    return False


with Fx() as f:
    f.driver.set_page_load_timeout(50)
    f.driver.set_script_timeout(60)
    grab(f, "https://www.mammut.com/us/en/products/2040-02210-0139/smart-2-0",
         "mammut_smart_dev.png", ["2040-02210", "smart"], ["logo", "fair", "icon", "flag"])
    grab(f, "https://www.mammut.com/us/en/products/2040-02261-0139/smart-2-0-belay-package",
         "mammut_smart_package.png", ["2040-02261", "package"], ["logo", "fair", "icon", "flag"])
    grab(f, "https://www.edelrid.com/int-en/sport/belay-devices/pinch/",
         "edelrid_pinch_dev.png", ["pinch"], ["fair", "logo", "menu", "banner", "inspiration"])
print("DONE")
