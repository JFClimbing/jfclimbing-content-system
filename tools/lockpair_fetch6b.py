# -*- coding: utf-8 -*-
"""第三轮：用真实产品页抓图（Mammut Smart 2.0 / DMM Pivot 套装 / Edelrid PINCH / Kiwi 3Lock）。"""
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
function push(s,w,h,alt){ if(!s||s.indexOf('data:')===0) return;
  if(w>=300&&h>=200) r.push([s,w,h,alt||'']); }
document.querySelectorAll('img').forEach(function(im){
  push(im.currentSrc||im.src||'', im.naturalWidth||0, im.naturalHeight||0, im.alt);
});
document.querySelectorAll('picture source').forEach(function(se){
  var ss=se.srcset||''; if(ss){ var f=ss.split(',')[0].trim().split(' ')[0]; push(f,0,0,'srcset'); }
});
return r;
"""


def run(f, url, keys, name, skip=()):
    print("=" * 70)
    print(name)
    try:
        f.driver.get(url)
    except Exception:
        pass
    time.sleep(3)
    try:
        f.driver.execute_script("window.scrollTo(0, 900)")
    except Exception:
        pass
    time.sleep(1.5)
    title = f.driver.title
    imgs = f.driver.execute_script(COLLECT_JS) or []
    print("   title:", title[:60], "| imgs:", len(imgs))
    if not imgs:
        print("   [x] 无图")
        return False

    def score(it):
        s, w, h, alt = it
        low = (s + " " + alt).lower()
        if any(x in low for x in skip):
            return (-99, 0)
        hit = any(k.lower() in low for k in keys)
        return (1 if hit else 0, w or 0)

    imgs.sort(key=score, reverse=True)
    for s, w, h, alt in imgs[:5]:
        b64 = f.driver.execute_async_script(CANVAS_JS, s)
        if not isinstance(b64, str) or b64.startswith("ERR"):
            continue
        data = base64.b64decode(b64)
        if len(data) < 8000:
            continue
        with open(os.path.join(OUT, name), "wb") as fh:
            fh.write(data)
        print("   [ok]", name, len(data) // 1024, "KB  <-", s[-90:])
        return True
    print("   [x] 候选失败:", [i[0][-60:] for i in imgs[:3]])
    return False


with Fx() as f:
    f.driver.set_page_load_timeout(50)
    f.driver.set_script_timeout(60)
    run(f, "https://www.mammut.com/us/en/products/2040-02210-0139/smart-2-0",
        ["smart"], "mammut_smart_dev.png",
        skip=("logo", "icon", "flag", "banner", "header", "fair"))
    run(f, "https://dmmwales.com/products/pivot-phantom-hms-set-custom-text",
        ["pivot", "phantom"], "dmm_pivot_set.png",
        skip=("logo", "banner", "favicon", "404"))
    run(f, "https://www.edelrid.com/int-en/sport/belay-devices/pinch/",
        ["pinch"], "edelrid_pinch_dev.png",
        skip=("menu", "logo", "inspiration", "banner", "fair", "header"))
    run(f, "https://www.edelrid.com/int-en/sport/belay-devices/pinch/",
        ["kiwi"], "edelrid_kiwi_lock.png",
        skip=("menu", "logo", "inspiration", "banner", "fair", "header"))
print("DONE")
