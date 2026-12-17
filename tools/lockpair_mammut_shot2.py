# -*- coding: utf-8 -*-
"""Mammut 图：挡住的是 cookie 弹窗。先点 Only Essential，再按元素坐标截图裁图。"""
import sys, os, time
sys.path.insert(0, r"C:\Users\JF\.dsh\tools")
from fx import Fx
from selenium.webdriver.common.by import By
from PIL import Image

OUT = r"D:\骄峰运营\data\references\保护器主锁\lockimgs6"
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("https://www.mammut.com/us/en/products/2040-02210-0139/smart-2-0",
     "2040-02210_main", "mammut_smart_dev.png"),
    ("https://www.mammut.com/us/en/products/2040-02261-0139/smart-2-0-belay-package",
     "2040-02261_main", "mammut_smart_package.png"),
]

with Fx() as f:
    f.driver.set_page_load_timeout(50)
    f.driver.set_window_size(1440, 1000)
    for url, need, name in TARGETS:
        print("=" * 70)
        print(name)
        try:
            f.driver.get(url)
        except Exception:
            pass
        time.sleep(4)
        # 关 cookie 弹窗
        clicked = False
        for txt in ("Only Essential", "Accept All", "接受全部"):
            try:
                for b in f.driver.find_elements(By.XPATH, f"//*[normalize-space()='{txt}']"):
                    f.driver.execute_script("arguments[0].click();", b)
                    clicked = True
                    break
            except Exception:
                pass
            if clicked:
                break
        print("   cookie:", clicked)
        time.sleep(2)
        f.driver.execute_script("window.scrollTo(0,0)")
        time.sleep(1)
        # 主图：取第一张 620 高的轮播图，并滚到可见
        rect = f.driver.execute_script("""
        var best=null;
        document.querySelectorAll('img').forEach(function(im){
          var r=im.getBoundingClientRect();
          var src=(im.currentSrc||im.src||'');
          if(!best && src.indexOf(arguments[0])>=0 && r.width>300){ best=r; }
        });
        if(!best) return null;
        window.scrollTo(0, Math.max(0, best.top - 80));
        return null;
        """, need)
        time.sleep(1.2)
        box = f.driver.execute_script("""
        var best=null;
        document.querySelectorAll('img').forEach(function(im){
          var r=im.getBoundingClientRect();
          var src=(im.currentSrc||im.src||'');
          if(!best && src.indexOf(arguments[0])>=0 && r.width>300){ best=r; }
        });
        if(!best) return null;
        return [best.left, best.top, best.width, best.height];
        """, need)
        if not box:
            print("   [x] 找不到主图元素")
            continue
        tmp = os.path.join(OUT, "_tmp_shot.png")
        f.driver.save_screenshot(tmp)
        im = Image.open(tmp).convert("RGB")
        sx = im.width / 1440.0
        l, t, w, h = box
        crop = (max(0, int((l - 4) * sx)), max(0, int((t - 4) * sx)),
                min(im.width, int((l + w + 4) * sx)), min(im.height, int((t + h + 4) * sx)))
        if crop[2] - crop[0] < 200:
            print("   [x] 裁出来太小", crop)
            continue
        im.crop(crop).save(os.path.join(OUT, name))
        print("   [ok]", name, crop)
print("DONE")
