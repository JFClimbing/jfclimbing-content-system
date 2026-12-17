import sys, time, json, re
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

BASE = "https://www.petzl.com"

with Fx() as f:
    f.driver.set_page_load_timeout(45)
    try:
        f.driver.get(BASE + "/us/en/sport/products/belay-devices-with-cam-assisted-blocking/")
    except Exception:
        pass
    time.sleep(2.5)
    links = f.driver.execute_script("""
      return Array.from(document.querySelectorAll('a[href]'))
        .map(a=>[a.textContent.trim().replace(/\\s+/g,' ').slice(0,60), a.href])
        .filter(x=>/grigri|neox|belay/i.test(x[0]) || /grigri|neox/i.test(x[1]));
    """)
    seen = set()
    for t, h in links:
        if h in seen:
            continue
        seen.add(h)
        print("LINK |", t, "|", h)
