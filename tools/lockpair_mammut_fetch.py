# -*- coding: utf-8 -*-
"""Mammut 图：用页面里的 fetch（带站点 cookie）把二进制取回来，再 base64 出页面。
跨域会挡 fetch，但同一站内的 /images/... 是同源的，可以直接 fetch。"""
import sys, os, time, base64
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
os.makedirs(OUT, exist_ok=True)

FETCH_JS = r"""
var done = arguments[arguments.length - 1];
var src = arguments[0];
fetch(src, {credentials: 'include'})
  .then(function(r){
     if (!r.ok) { done('ERR ' + r.status); return null; }
     return r.arrayBuffer();
  })
  .then(function(buf){
     if (!buf) return;
     var b = new Uint8Array(buf), s = '';
     for (var i = 0; i < b.length; i++) s += String.fromCharCode(b[i]);
     done(btoa(s));
  })
  .catch(function(e){ done('ERR ' + e.message); });
"""

LIST_JS = r"""
var r=[];
document.querySelectorAll('img').forEach(function(im){
  var s=im.currentSrc||im.src||'';
  if(!s||s.indexOf('data:')===0) return;
  if((im.naturalWidth||0)>=600) r.push([s, im.naturalWidth, im.naturalHeight]);
});
return r;
"""

TARGETS = [
    ("https://www.mammut.com/us/en/products/2040-02210-0139/smart-2-0", "2040-02210", "mammut_smart_dev.png"),
    ("https://www.mammut.com/us/en/products/2040-02261-0139/smart-2-0-belay-package", "2040-02261", "mammut_smart_package.png"),
]

with Fx() as f:
    f.driver.set_page_load_timeout(50)
    f.driver.set_script_timeout(90)
    for url, need, name in TARGETS:
        print("=" * 70)
        print(name)
        try:
            f.driver.get(url)
        except Exception:
            pass
        time.sleep(4)
        imgs = f.driver.execute_script(LIST_JS) or []
        pick = None
        for s, w, h in imgs:
            if need in s and "_main" in s:
                pick = s
                break
        if not pick:
            for s, w, h in imgs:
                if need in s:
                    pick = s
                    break
        print("   pick:", (pick or "")[-100:])
        if not pick:
            print("   [x] 没找到主图")
            continue
        b64 = f.driver.execute_async_script(FETCH_JS, pick)
        if not isinstance(b64, str) or b64.startswith("ERR"):
            print("   [x] fetch 失败:", str(b64)[:90])
            continue
        data = base64.b64decode(b64)
        with open(os.path.join(OUT, name), "wb") as fh:
            fh.write(data)
        print("   [ok]", name, len(data) // 1024, "KB")
print("DONE")
