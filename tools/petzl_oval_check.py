import sys, time, os
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx

URLS = [
    ("ATTACHE BAR", "https://www.petzl.com/us/en/sport/products/carabiners-quickdraws-slings/locking-carabiners/ATTACHE-BAR-SPO_a2mw0000002a0u0AA"),
    ("OK (oval)", "https://www.petzl.com/us/en/sport/products/carabiners-quickdraws-slings/locking-carabiners"),
    ("PEARLOCK", "https://www.blackdiamondequipment.com/products/pearlock-screwgate-carabiner"),
]

with Fx() as f:
    f.driver.set_page_load_timeout(45)
    for name, url in URLS:
        try:
            f.driver.get(url)
        except Exception:
            pass
        time.sleep(2)
        txt = f.driver.execute_script(
            "var b=document.body.innerText||''; return b.slice(0,20000);")
        low = txt.lower()
        print("=" * 60)
        print(name, "| title:", f.driver.title[:60], "| len:", len(txt))
        for kw in ("oval", "o-shape", "hms", "belay", "pear"):
            idx = 0
            hits = 0
            while hits < 2:
                i = low.find(kw, idx)
                if i < 0:
                    break
                print(f"   [{kw}] ...{txt[max(0,i-70):i+90].replace(chr(10),' ')}...")
                idx = i + len(kw)
                hits += 1
