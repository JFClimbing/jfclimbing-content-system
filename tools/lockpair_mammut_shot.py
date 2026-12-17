# -*- coding: utf-8 -*-
"""Mammut Smart 2.0 / Smart HMS：Mammut 图走 Cloudflare，两条路都不通。
改用「官网产品页整页截图 + 裁图」：截图不经过跨域，浏览器自己就能渲染。"""
import sys, os, time
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx
from selenium.webdriver.common.by import By
from PIL import Image

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("https://www.mammut.com/us/en/products/2040-02210-0139/smart-2-0", "mammut_smart_dev.png"),
    ("https://www.mammut.com/us/en/products/2040-02261-0139/smart-2-0-belay-package", "mammut_smart_package.png"),
]

with Fx() as f:
    f.driver.set_page_load_timeout(50)
    f.driver.set_window_size(1440, 1000)
    for url, name in TARGETS:
        print("=" * 70)
        print(name)
        try:
            f.driver.get(url)
        except Exception:
            pass
        time.sleep(4)
        # 主图 img 元素：naturalWidth 最大且带产品编号
        elems = f.driver.find_elements(By.CSS_SELECTOR, "img")
        best, best_w = None, 0
        for e in elems:
            try:
                w = f.driver.execute_script("return arguments[0].naturalWidth;", e)
                if w and w > best_w:
                    best_w, best = w, e
            except Exception:
                pass
        if not best:
            print("   [x] 无 img")
            continue
        try:
            f.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", best)
        except Exception:
            pass
        time.sleep(1.5)
        tmp = os.path.join(OUT, "_tmp_shot.png")
        f.driver.execute_script("window.scrollTo(0,0)");
        time.sleep(0.6)
        f.driver.save_screenshot(tmp)
        im = Image.open(tmp).convert("RGB")
        loc = best.location
        size = best.size
        # 浏览器内坐标 -> 截图坐标（DPR 1 情况下一致）
        box = (max(0, loc["x"] - 6), max(0, loc["y"] - 6),
               min(im.width, loc["x"] + size["width"] + 6),
               min(im.height, loc["y"] + size["height"] + 6))
        if box[2] - box[0] < 200 or box[3] - box[1] < 200:
            print("   [x] 尺寸太小", box)
            continue
        im.crop(box).save(os.path.join(OUT, name))
        print("   [ok]", name, "crop", box)
print("DONE")
