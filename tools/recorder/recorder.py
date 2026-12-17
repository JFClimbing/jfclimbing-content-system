# -*- coding: utf-8 -*-
"""选区录屏（Windows / ffmpeg gdigrab）—— 按需改变录制区域大小。
用法：
  python recorder.py                # 打开选择器（拖拽选区 / 竖屏 1080x1920 / 横屏 1920x1080）
  python recorder.py --rect 100,200,1080,1920 --seconds 10 --out x.mp4
  python recorder.py --presets      # 只列出预设
"""
import argparse, datetime, json, os, subprocess, sys, time

FFMPEG = r"D:\kdenlive_app\bin\ffmpeg.exe"
FFPROBE = r"D:\kdenlive_app\bin\ffprobe.exe"
OUTDIR = r"D:\骄峰运营\workspace\录屏"

def now_name():
    return time.strftime("录制_%Y%m%d_%H%M%S.mp4")

def screen_size():
    import ctypes
    u = ctypes.windll.user32
    u.SetProcessDPIAware()
    return u.GetSystemMetrics(0), u.GetSystemMetrics(1)

def presets():
    W, H = screen_size()
    raw = [
        ("竖屏 9:16 · 1080x1920", 1080, 1920),
        ("竖屏 9:16 · 720x1280", 720, 1280),
        ("横屏 16:9 · 1920x1080", 1920, 1080),
        ("屏幕一半（右）", W // 2, H),
        ("全屏", W, H),
    ]
    out = []
    for label, w, h in raw:
        cw, ch = min(w, W), min(h, H)
        note = "" if (cw == w and ch == h) else f"（超出屏幕，压到 {cw}x{ch}）"
        out.append((label + note, cw, ch))
    return out

def even(n):
    return n - (n % 2)

def record(x, y, w, h, seconds, out, fps=30, crf=18):
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    w, h = even(int(w)), even(int(h))
    cmd = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
           "-f", "gdigrab", "-framerate", str(fps),
           "-offset_x", str(int(x)), "-offset_y", str(int(y)),
           "-video_size", f"{w}x{h}", "-i", "desktop",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    if seconds:
        cmd += ["-t", str(seconds)]
    cmd += [out]
    print(f"[录屏] 区域 {w}x{h} @({x},{y}) → {out}")
    for i in (3, 2, 1):
        print(f"  {i}...", end=" ", flush=True); time.sleep(1)
    print("开始")
    if seconds:
        subprocess.run(cmd, check=True)
        return out
    # 手动停止：回车结束
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    print("[录屏] 录制中…… 按【回车】停止")
    try:
        input()
    except (KeyboardInterrupt, EOFError):
        pass
    try:
        p.stdin.write(b"q"); p.stdin.flush()
    except Exception:
        pass
    p.wait()
    return out

def probe(path):
    try:
        r = subprocess.run([FFPROBE, "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=width,height,r_frame_rate",
                            "-show_entries", "format=duration,size",
                            "-of", "json", path], capture_output=True, text=True)
        j = json.loads(r.stdout or "{}")
        s = (j.get("streams") or [{}])[0]; f = j.get("format") or {}
        return f"{s.get('width')}x{s.get('height')} {s.get('r_frame_rate')} {float(f.get('duration',0)):.2f}s {int(f.get('size',0))/1048576:.1f}MB"
    except Exception as e:
        return f"(读不出: {e})"

def gui():
    import tkinter as tk
    W, H = screen_size()
    root = tk.Tk(); root.title("录屏"); root.attributes("-topmost", True)
    root.geometry("420x300+80+80"); root.configure(bg="#111316")
    tk.Label(root, text="选一个方式开始录屏", bg="#111316", fg="#FFC72C",
             font=("Microsoft YaHei UI", 14, "bold")).pack(pady=(14, 6))
    choice = {"mode": None, "rect": None}

    def pick_full(w, h):
        choice["mode"] = "rect"; choice["rect"] = (0, 0, w, h); root.destroy()

    for label, w, h in presets():
        b = tk.Button(root, text=label, width=34, bg="#1b1f26", fg="#e8e8e4",
                      activebackground="#2a3038", activeforeground="#FFC72C",
                      relief="flat", font=("Microsoft YaHei UI", 10),
                      command=lambda w=w, h=h: pick_full(w, h))
        b.pack(pady=3)

    def drag():
        choice["mode"] = "drag"; root.destroy()

    tk.Button(root, text="拖拽选区（任意大小）", width=34, bg="#FFC72C", fg="#111316",
              relief="flat", font=("Microsoft YaHei UI", 10, "bold"),
              command=drag).pack(pady=(10, 4))
    root.mainloop()

    if choice["mode"] == "drag":
        return drag_select()
    return choice["rect"]

def drag_select():
    import tkinter as tk
    W, H = screen_size()
    root = tk.Tk(); root.attributes("-fullscreen", True); root.attributes("-alpha", 0.28)
    root.configure(bg="black"); root.attributes("-topmost", True)
    c = tk.Canvas(root, bg="black", highlightthickness=0); c.pack(fill="both", expand=True)
    st = {"x": 0, "y": 0}
    rect = c.create_rectangle(0, 0, 0, 0, outline="#FFC72C", width=3)
    txt = c.create_text(20, 20, anchor="nw", fill="#FFC72C", font=("Consolas", 16), text="按住左键拖出录制区域")
    res = {"r": None}

    def down(e):
        st["x"], st["y"] = e.x_root, e.y_root

    def move(e):
        c.coords(rect, st["x"], st["y"], e.x_root, e.y_root)
        c.itemconfig(txt, text=f"{abs(e.x_root-st['x'])} x {abs(e.y_root-st['y'])}  (松开确认，Esc 取消)")

    def up(e):
        x0, y0 = min(st["x"], e.x_root), min(st["y"], e.y_root)
        x1, y1 = max(st["x"], e.x_root), max(st["y"], e.y_root)
        if x1 - x0 > 40 and y1 - y0 > 40:
            res["r"] = (x0, y0, x1 - x0, y1 - y0)
        root.destroy()

    c.bind("<Button-1>", down); c.bind("<B1-Motion>", move); c.bind("<ButtonRelease-1>", up)
    root.bind("<Escape>", lambda e: root.destroy())
    root.mainloop()
    return res["r"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rect", help="x,y,w,h")
    ap.add_argument("--seconds", type=float, default=0, help="0=回车停止")
    ap.add_argument("--out")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--presets", action="store_true")
    a = ap.parse_args()

    if a.presets:
        for label, w, h in presets(): print(f"{label}\t{w}x{h}")
        return

    if a.rect:
        x, y, w, h = [int(v) for v in a.rect.split(",")]
    else:
        r = gui()
        if not r:
            print("已取消"); return
        x, y, w, h = r

    out = a.out or os.path.join(OUTDIR, now_name())
    if not out.lower().endswith(".mp4"): out += ".mp4"
    record(x, y, w, h, a.seconds, out, a.fps, a.crf)
    print("[完成]", probe(out))
    print(out)

if __name__ == "__main__":
    main()
