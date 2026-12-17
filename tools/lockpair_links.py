# -*- coding: utf-8 -*-
"""从各站集合页 DOM 里把真实产品链接挖出来（DMM 有 Cloudflare 校验，只能走浏览器）。"""
import sys, time
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

PAGES = [
    ("DMM-BELAY", "https://dmmwales.com/collections/belay"),
    ("DMM-LOCK", "https://dmmwales.com/collections/locking-carabiners"),
    ("MAMMUT-BELAY", "https://www.mammut.com/us/en/category/5877/belay-devices"),
]

JS = r"""
var out = [];
document.querySelectorAll('a[href]').forEach(function(a){
  var h = a.getAttribute('href') || '';
  if (/\/products\//.test(h) || /\/products\//.test(h)) out.push(h);
  else if (h.indexOf('/us/en/products/') === 0 || h.indexOf('/en/products/') === 0) out.push(h);
});
var seen = {}; var uniq = [];
out.forEach(function(h){ if(!seen[h]){seen[h]=1; uniq.push(h);} });
return uniq;
"""

with Fx() as f:
    f.driver.set_page_load_timeout(60)
    for name, url in PAGES:
        try:
            f.driver.get(url)
        except Exception:
            pass
        time.sleep(4)
        try:
            f.driver.execute_script("window.scrollTo(0, 1500)")
        except Exception:
            pass
        time.sleep(2)
        links = f.driver.execute_script(JS) or []
        print("=" * 70)
        print(name, f.driver.title[:60], "| links:", len(links))
        for h in links[:40]:
            print("   ", h)
