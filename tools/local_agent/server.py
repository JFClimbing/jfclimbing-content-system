#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
本地 AI 操作台 —— 用本地 Ollama 模型（jf-agent / Qwen2.5-7B）驱动，能真的在本机执行命令。
只依赖 Python 标准库 + 本机 Ollama，不需要联网、不需要管理员。

启动：双击 启动操作台.cmd  → 浏览器打开 http://127.0.0.1:8899
"""
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
import urllib.error
import html as html_lib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent          # D:\骄峰运营
WEB_PORT = 8899
OLLAMA_PORT = 11437
OLLAMA_BASE = f"http://127.0.0.1:{OLLAMA_PORT}"
MAIN_OLLAMA = "http://127.0.0.1:11434"
OLLAMA_EXE = Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Ollama" / "ollama.exe"
DEFAULT_MODEL = "jf-agent:latest"
ALLOWED_MODELS = ["jf-agent:latest", "q25-3b-gpu:latest", "r1-8k-gpu:latest", "qwen2.5:3b"]
MAX_STEPS = 8
EXEC_TIMEOUT = 90

OLLAMA_ENV = {
    "OLLAMA_HOST": f"127.0.0.1:{OLLAMA_PORT}",
    "OLLAMA_VULKAN": "1",
    "GGML_VK_VISIBLE_DEVICES": "2",
    "OLLAMA_FLASH_ATTENTION": "1",
    "OLLAMA_KV_CACHE_TYPE": "q8_0",
    "OLLAMA_CONTEXT_LENGTH": "8192",
    "OLLAMA_MAX_LOADED_MODELS": "1",
    "OLLAMA_KEEP_ALIVE": "30m",
    "OLLAMA_DEBUG": "WARN",
    "OLLAMA_NOPRUNE": "1",
}

SYSTEM_PROMPT = (
    "你是「骄峰」的运营助理，跑在主人自己的电脑上（本地模型，不联网费用）。\n"
    "账号情况：抖音「骄峰 Rock Climber」\n"
    "定位：只做运动攀·顶绳/先锋技术分享，一项技术一期；要口语化，不堆机构背书，不写「教学」，收尾「跟教练练」。\n"
    "指标经验（抖音近 30 条）：中位播放 3,899；划走率中位 46.6%，划走率 <47% 算好；绳结类中位偏低（约 2,800），原理科普最高（约 7,500）；76% 播放来自发布后长尾。\n"
    "评分 rubric（0–5 分，综合=七项平均×2，0–10）：\n"
    "ER 情绪共鸣（看完有没有「原来这么简单」）；HP 钩子（10 秒内确认「这就是我要看的」）；QL 可复制内容密度（能直接照着做的步骤/清单）；"
    "NA 递进感（从简单到难，每步有为什么）；AB 受众广度（多少新手会遇到）；SR 趋势共振（当下搜索/讨论热度）；SAT 教学人格（像人说话，有态度）。\n"
    "你能用的工具：run_powershell / list_dir / read_file / write_file / open_path / web_search / fetch_url。\n"
    "规则：\n"
    "1. 需要看文件、跑命令、开程序，直接调用工具，不要只说「你可以这样做」。\n"
    "2. 要查热点、对标账号、平台规则、官方资料时，用 web_search 搜，再用 fetch_url 读具体页；不要凭记忆编数据。\n"
    "3. 引用数字必须标来源（链接或文件名）；查不到就说查不到。\n"
    "4. 打分时按 rubric 逐项给分 + 一句理由 + 综合分 + 播放区间预测，最后给三条可执行的改进。\n"
    "5. 命令用 PowerShell 语法，路径加引号，不要交互式命令；一次一步，看到结果再决定下一步。\n"
    "6. 不要执行删除大量文件、改系统设置、关机这类危险动作，除非主人明确要求。\n"
    "7. 最后用中文简短汇报：做了什么、结论、下一步。"
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "run_powershell",
            "description": "在本机 Windows 上执行一条 PowerShell 命令并返回输出（最常用）",
            "parameters": {
                "type": "object",
                "properties": {"command": {"type": "string", "description": "要执行的 PowerShell 命令"}},
                "required": ["command"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_dir",
            "description": "列出一个目录下的文件和文件夹",
            "parameters": {
                "type": "object",
                "properties": {"path": {"type": "string", "description": "目录路径，例如 D:\\骄峰运营"}},
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取一个文本文件的前若干行",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "文件路径"},
                    "max_chars": {"type": "integer", "description": "最多读多少字符，默认 3000"},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "写一个文本文件（会覆盖同名文件）",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "文件路径"},
                    "content": {"type": "string", "description": "要写入的内容"},
                },
                "required": ["path", "content"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "web_search",
            "description": "联网搜索（Bing），返回标题+链接+摘要。查热点、对标账号、平台规则、官方资料时用",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "搜索词，例如「攀岩 新手 顶绳 教程」"},
                    "n": {"type": "integer", "description": "返回几条，默认 6"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "fetch_url",
            "description": "打开一个网页并返回正文纯文本（前 4000 字），用于读搜索结果的具体内容",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string", "description": "http/https 网址"},
                    "max_chars": {"type": "integer", "description": "最多返回多少字，默认 4000"},
                },
                "required": ["url"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "open_path",
            "description": "用系统默认方式打开一个文件夹、文件或网址（例如打开资源管理器、打开剪映、打开网页）",
            "parameters": {
                "type": "object",
                "properties": {"target": {"type": "string", "description": "路径或网址"}},
                "required": ["target"],
            },
        },
    },
]

_lock = threading.Lock()
_session = {"messages": [{"role": "system", "content": SYSTEM_PROMPT}], "model": DEFAULT_MODEL}


def http_json(url, payload=None, timeout=300):
    data = None
    headers = {"Content-Type": "application/json"}
    if payload is not None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def ollama_alive():
    try:
        http_json(f"{OLLAMA_BASE}/api/version", timeout=3)
        return True
    except Exception:
        return False


def free_main_ollama_vram():
    """把 11434 上旧配置加载的模型卸掉，腾显存（失败无所谓）"""
    try:
        ps = http_json(f"{MAIN_OLLAMA}/api/ps", timeout=3)
        for m in ps.get("models", []):
            http_json(f"{MAIN_OLLAMA}/api/generate", {"model": m["name"], "keep_alive": 0}, timeout=20)
    except Exception:
        pass


def ensure_ollama():
    if ollama_alive():
        return True
    if not OLLAMA_EXE.exists():
        return False
    env = dict(os.environ)
    env.update(OLLAMA_ENV)
    flags = 0
    if os.name == "nt":
        flags = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    subprocess.Popen([str(OLLAMA_EXE), "serve"], env=env, cwd=str(OLLAMA_EXE.parent),
                     creationflags=flags, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(60):
        if ollama_alive():
            return True
        time.sleep(1)
    return False


def truncate(text, limit=3500):
    if text is None:
        return ""
    text = str(text)
    return text if len(text) <= limit else text[:limit] + f"\n…（截断，共 {len(text)} 字）"


def run_powershell(command):
    try:
        p = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", command],
                           capture_output=True, timeout=EXEC_TIMEOUT)
        out = p.stdout.decode("gbk", errors="replace") if p.stdout else ""
        err = p.stderr.decode("gbk", errors="replace") if p.stderr else ""
        body = out.strip()
        if err.strip():
            body += ("\n[stderr]\n" + err.strip())
        if not body:
            body = "（命令没有输出）"
        return f"exit={p.returncode}\n{truncate(body)}"
    except subprocess.TimeoutExpired:
        return f"命令超时（>{EXEC_TIMEOUT}s），已终止。"
    except Exception as e:
        return f"执行失败：{e}"


# ---------------- 联网（Bing 搜索 + 网页正文） ----------------
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")


def _http_get(url, timeout=20, referer=None):
    headers = {
        "User-Agent": UA,
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.6",
        "Accept": "text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8",
        "Accept-Encoding": "identity",
    }
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        ctype = r.headers.get("Content-Type", "")
        enc = (r.headers.get("Content-Encoding") or "").lower()
    if "gzip" in enc:
        import gzip
        raw = gzip.decompress(raw)
    elif "deflate" in enc:
        import zlib
        raw = zlib.decompress(raw, -zlib.MAX_WBITS)
    return raw, ctype


def _decode(raw, ctype=""):
    m = re.search(r"charset=([\w-]+)", ctype or "", re.I)
    if not m:
        head = raw[:2048].decode("ascii", "ignore")
        m = re.search(r'charset=["\']?([\w-]+)', head, re.I)
    enc = (m.group(1) if m else "utf-8").lower()
    if enc in ("gb2312", "gbk"):
        enc = "gb18030"
    try:
        return raw.decode(enc, "replace")
    except Exception:
        return raw.decode("utf-8", "replace")


def strip_html(text):
    text = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", text)
    text = re.sub(r"(?is)<br\s*/?>", "\n", text)
    text = re.sub(r"(?is)</(p|div|li|h[1-6]|tr|section|article)>", "\n", text)
    text = re.sub(r"(?s)<[^>]+>", " ", text)
    text = html_lib.unescape(text)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return text.strip()


def _parse_engine(html, n, base=""):
    """通用结果解析：h3>a 标题+链接，后面一段取摘要"""
    out = []
    for m in re.finditer(r'(?is)<h3[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html):
        href = html_lib.unescape(m.group(1)).strip()
        title = strip_html(m.group(2))[:90]
        if not title or href.startswith("javascript"):
            continue
        if href.startswith("/") and base:
            href = base + href
        tail = html[m.end():m.end() + 1500]
        cut = re.search(r"(?i)<h3", tail)
        if cut:
            tail = tail[:cut.start()]
        snippet = strip_html(tail)
        snippet = re.sub(r"(?i)(word文档|pdf文档|广告)\s*", "", snippet)
        snippet = re.sub(r"<[^>]*$", "", snippet).strip()[:150]
        if title in [o[0] for o in out]:
            continue
        out.append((title, href, snippet))
        if len(out) >= n:
            break
    return out


def _parse_rss(xml, n):
    out = []
    for it in re.findall(r"(?is)<item>(.*?)</item>", xml)[:n]:
        t = re.search(r"(?is)<title>(.*?)</title>", it)
        l = re.search(r"(?is)<link>(.*?)</link>", it)
        d = re.search(r"(?is)<description>(.*?)</description>", it)
        out.append((strip_html(t.group(1))[:90] if t else "",
                    html_lib.unescape(l.group(1)) if l else "",
                    strip_html(d.group(1))[:150] if d else ""))
    return [o for o in out if o[0]]


def web_search(query, n=6):
    n = max(1, min(int(n or 6), 10))
    q = urllib.parse.quote(query)
    engines = [
        ("搜狗", f"https://www.sogou.com/web?query={q}", "html", "https://www.sogou.com"),
        ("360", f"https://www.so.com/s?q={q}", "html", "https://www.so.com"),
        ("Bing", f"https://www.bing.com/search?format=rss&q={q}&mkt=zh-CN", "rss", ""),
    ]
    last_err = ""
    for name, url, kind, base in engines:
        try:
            raw, ctype = _http_get(url, timeout=20, referer="https://www.baidu.com/")
            text = _decode(raw, ctype)
            items = _parse_rss(text, n) if kind == "rss" else _parse_engine(text, n, base)
        except Exception as e:
            last_err = f"{name}: {e}"
            continue
        if len(items) < 2:
            continue
        lines = [f"搜索：{query}（来源 {name}，{len(items)} 条）", ""]
        for i, (title, href, snippet) in enumerate(items, 1):
            lines.append(f"{i}. {title}\n   {href}\n   {snippet}")
        return "\n".join(lines)
    return f"搜索失败（{last_err or '所有引擎都没返回结果'}）。换个关键词，或直接给我网址用 fetch_url 读。"


def fetch_url(url, max_chars=4000):
    if not re.match(r"^https?://", url or "", re.I):
        return "只支持 http/https 网址"
    try:
        raw, ctype = _http_get(url, timeout=30, referer="https://www.bing.com/")
    except urllib.error.HTTPError as e:
        if e.code == 403:
            return (f"打开失败：HTTP 403（站点拒绝程序访问，知乎/百度百科/theCrag 常见）。\n"
                    "换办法：用 web_search 看摘要，或换一个能访问的来源（官方文档、公众号文章、B 站简介等）。")
        return f"打开失败：HTTP {e.code} {e.reason}"
    except Exception as e:
        return f"打开失败：{e}"
    body = _decode(raw, ctype)
    if "html" in (ctype or "").lower() or body.lstrip().startswith("<"):
        title = ""
        mt = re.search(r"(?is)<title[^>]*>(.*?)</title>", body)
        if mt:
            title = strip_html(mt.group(1))[:120]
        txt = strip_html(body)
        head = f"标题：{title}\n网址：{url}\n\n" if title else f"网址：{url}\n\n"
    else:
        head = f"网址：{url}\n\n"
        txt = body
    return head + truncate(txt, int(max_chars or 4000))


def exec_tool(name, args):
    args = args or {}
    if name == "run_powershell":
        return run_powershell(args.get("command", ""))
    if name == "list_dir":
        path = args.get("path", ".")
        try:
            items = sorted(Path(path).iterdir(), key=lambda p: (p.is_file(), p.name.lower()))
            lines = [f"{'[文件]' if p.is_file() else '[目录]'} {p.name}" for p in items[:80]]
            return f"{path} 共 {len(items)} 项：\n" + "\n".join(lines)
        except Exception as e:
            return f"列目录失败：{e}"
    if name == "read_file":
        try:
            text = Path(args.get("path", "")).read_text(encoding="utf-8", errors="replace")
            return truncate(text, int(args.get("max_chars") or 3000))
        except Exception as e:
            return f"读取失败：{e}"
    if name == "write_file":
        try:
            p = Path(args.get("path", ""))
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(args.get("content", ""), encoding="utf-8")
            return f"已写入 {p}（{len(args.get('content',''))} 字）"
        except Exception as e:
            return f"写入失败：{e}"
    if name == "web_search":
        return web_search(args.get("query", ""), args.get("n", 6))
    if name == "fetch_url":
        return fetch_url(args.get("url", ""), args.get("max_chars", 4000))
    if name == "open_path":
        target = args.get("target", "")
        try:
            if re.match(r"^https?://", target, re.I):
                os.startfile(target)  # noqa: S606
            else:
                p = Path(target)
                if p.exists() or "\\" in target or "/" in target:
                    os.startfile(str(p))  # noqa: S606
                else:
                    subprocess.Popen(["cmd", "/c", "start", "", target])
            return f"已打开：{target}"
        except Exception as e:
            return f"打开失败：{e}"
    return f"未知工具：{name}"


def chat(messages, model):
    payload = {
        "model": model,
        "messages": messages,
        "tools": TOOLS,
        "stream": False,
        "options": {"temperature": 0.4, "num_ctx": 8192, "num_predict": 900},
    }
    r = http_json(f"{OLLAMA_BASE}/api/chat", payload, timeout=600)
    return r.get("message", {}), r


def run_task(text, auto=True, max_steps=MAX_STEPS):
    steps = []
    t0 = time.time()
    with _lock:
        _session["messages"].append({"role": "user", "content": text})
        model = _session["model"]
        for i in range(max_steps):
            msg, raw = chat(_session["messages"], model)
            tool_calls = msg.get("tool_calls") or []
            content = (msg.get("content") or "").strip()
            if not tool_calls:
                _session["messages"].append({"role": "assistant", "content": content})
                return {"ok": True, "reply": content or "（模型没有输出）", "steps": steps,
                        "elapsed": round(time.time() - t0, 1), "model": model}
            _session["messages"].append({"role": "assistant", "content": content, "tool_calls": tool_calls})
            for call in tool_calls:
                fn = call.get("function", {})
                name = fn.get("name", "")
                args = fn.get("arguments")
                if isinstance(args, str):
                    try:
                        args = json.loads(args)
                    except Exception:
                        args = {}
                if not auto:
                    return {"ok": True, "pending": True, "tool": name, "args": args,
                            "steps": steps, "model": model,
                            "reply": "等待你确认执行：" + json.dumps(args, ensure_ascii=False)}
                result = exec_tool(name, args)
                steps.append({"tool": name, "args": args, "result": truncate(result, 1200)})
                _session["messages"].append({"role": "tool", "content": truncate(result, 6000), "tool_name": name})
        _session["messages"].append({"role": "assistant", "content": "（达到步数上限，已停）"})
    return {"ok": True, "reply": "达到最大步数，先停在这里。你可以接着说下一步。", "steps": steps,
            "elapsed": round(time.time() - t0, 1), "model": model}


# ---------------- 运营一键（确定性脚本，不依赖模型） ----------------
FFPROBE = r"D:\kdenlive_app\bin\ffprobe.exe"
PIECES_ROOT = Path(r"D:\骄峰运营\成片")
RAW_ROOT = Path(r"C:\Users\JF\Desktop\原始素材")
MANUAL_ROOT = Path(r"D:\骄峰运营\ops-manual")
DELIVERY_ROOT = Path(r"D:\骄峰运营\野攀拍摄_可发微信")
BLACKLIST = ["导向环", "女贞结", "释放孔", "上锁", "下锁"]


def probe_duration(path):
    try:
        p = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration",
                            "-of", "default=nw=1:nk=1", str(path)], capture_output=True, timeout=30)
        return round(float(p.stdout.decode("utf-8", "replace").strip() or 0), 1)
    except Exception:
        return None


def fmt_size(n):
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024 or unit == "GB":
            return f"{n:.1f}{unit}" if unit != "B" else f"{int(n)}B"
        n /= 1024


def op_pieces():
    if not PIECES_ROOT.exists():
        return "还没建成片目录（D:\\骄峰运营\\成片）"
    dirs = sorted([d for d in PIECES_ROOT.iterdir() if d.is_dir()], reverse=True)[:3]
    lines = ["# 成片盘点", ""]
    for d in dirs:
        mp4s = sorted(d.glob("*.mp4"))
        total = sum(m.stat().st_size for m in mp4s)
        lines.append(f"## {d.name} — {len(mp4s)} 个 mp4，共 {fmt_size(total)}")
        for m in mp4s:
            dur = probe_duration(m)
            lines.append(f"- {m.name}  {fmt_size(m.stat().st_size)}  {dur if dur else '?'}s")
        lines.append("")
    out = "\n".join(lines)
    try:
        latest = dirs[0]
        (latest / "交付清单_自动生成.md").write_text(out, encoding="utf-8")
        out += f"\n（已写入 {latest}\\交付清单_自动生成.md）"
    except Exception:
        pass
    return out


def op_materials():
    if not RAW_ROOT.exists():
        return f"没找到素材目录 {RAW_ROOT}"
    lines = ["# 素材盘点", ""]
    grand = 0
    for d in sorted([x for x in RAW_ROOT.iterdir() if x.is_dir()]):
        files = [f for f in d.rglob("*") if f.is_file()]
        vids = [f for f in files if f.suffix.lower() in (".mp4", ".mov", ".mxf")]
        size = sum(f.stat().st_size for f in files)
        grand += size
        sub = sorted({str(f.parent.relative_to(d)) for f in vids if f.parent != d})
        extra = f"，含子目录 {len(sub)} 个" if sub else ""
        lines.append(f"## {d.name} — {len(vids)} 个视频 / {len(files)} 个文件，{fmt_size(size)}{extra}")
    lines.append("")
    lines.append(f"合计：{fmt_size(grand)}")
    return "\n".join(lines)


def op_terms():
    hits = []
    scanned = 0
    patterns = [(w, re.compile(re.escape(w))) for w in BLACKLIST[:3]]
    # 上锁/下锁：排除「两下锁门」「一下锁」这类量词+下锁 的正常说法，只抓真的误用
    for w in ("上锁", "下锁"):
        patterns.append((w, re.compile(r"(?<![两一几三多这那先再0-9])" + w)))
    if MANUAL_ROOT.exists():
        files = sorted([f for f in MANUAL_ROOT.glob("*.md") if f.is_file()],
                       key=lambda f: f.stat().st_mtime, reverse=True)[:15]
        for f in files:
            scanned += 1
            try:
                for i, line in enumerate(f.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if "黑名单" in line or "术语规范" in line:
                        continue
                    for w, pat in patterns:
                        if pat.search(line):
                            hits.append(f"{f.name}:{i}  「{w}」 {line.strip()[:70]}")
                            break
            except Exception:
                continue
    head = f"# 术语黑名单自检（最近 {scanned} 份脚本）\n"
    if not hits:
        return head + "\n黑名单词 0 命中 ✓（导向环 / 女贞结 / 释放孔 / 上锁 / 下锁）"
    return head + f"\n疑似命中 {len(hits)} 处（人工确认）：\n" + "\n".join(hits[:40])


def op_pending():
    lines = ["# 待发清单", ""]
    if DELIVERY_ROOT.exists():
        pdfs = sorted([p for p in DELIVERY_ROOT.glob("*.pdf") if p.is_file()],
                      key=lambda p: p.stat().st_mtime, reverse=True)[:8]
        lines.append("## 最近出的 PDF（脚本/报告）")
        for p in pdfs:
            lines.append(f"- {p.name}  {fmt_size(p.stat().st_size)}")
        lines.append("")
    if PIECES_ROOT.exists():
        dirs = sorted([d for d in PIECES_ROOT.iterdir() if d.is_dir()], reverse=True)[:1]
        for d in dirs:
            lines.append(f"## 成片（{d.name}）")
            for m in sorted(d.glob("*.mp4")):
                lines.append(f"- {m.name}  {fmt_size(m.stat().st_size)}")
    return "\n".join(lines)


def llm(prompt, system=None, num_predict=900, temperature=0.5):
    """不挂工具的纯问答（给运营一键用）"""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    payload = {
        "model": _session["model"],
        "messages": messages,
        "stream": False,
        "options": {"temperature": temperature, "num_ctx": 8192, "num_predict": num_predict},
    }
    try:
        r = http_json(f"{OLLAMA_BASE}/api/chat", payload, timeout=600)
        return (r.get("message", {}) or {}).get("content", "").strip()
    except Exception as e:
        return f"（本地模型调用失败：{e}）"


OPS_RUBRIC_SYSTEM = (
    "你是攀岩自媒体运营评分员，按 rubric 给分（0–5 分）。只输出一次，不要重复、不要分两段。\n"
    "判断要具体到脚本里的台词或画面；不要空话。\n"
    "参考基线：抖音中位播放 3,899；划走率 <47% 才算好；绳结类偏弱、原理科普偏强。\n"
    "严格按下面 11 行输出（每行一句，不要多也不要少）：\n"
    "ER=分|理由\nHP=分|理由\nQL=分|理由\nNA=分|理由\nAB=分|理由\nSR=分|理由\nSAT=分|理由\n"
    "综合=分（七项平均×2，0–10，保留一位小数）\n"
    "预测=首日播放中枢数字 区间数字-数字\n"
    "改进=第一条；第二条；第三条"
)

DIMS = [("ER", "情绪共鸣"), ("HP", "钩子"), ("QL", "可复制密度"), ("NA", "递进感"),
        ("AB", "受众广度"), ("SR", "趋势共振"), ("SAT", "教学人格")]


def _score_from_text(text):
    scores, reasons = {}, {}
    for key, _label in DIMS:
        m = re.search(rf"{key}\s*[=:：]\s*([0-5](?:\.\d)?)\s*[|｜:：]?\s*(.*)", text)
        if m:
            scores[key] = float(m.group(1))
            r = re.sub(r"^[理由：:\s|｜]+", "", m.group(2).strip())
            reasons[key] = r[:80]
    return scores, reasons


def op_score():
    script = _newest("*逐步脚本*.md") or _newest("*视频脚本*.md")
    if not script:
        return "没找到脚本（ops-manual 里没有 *逐步脚本*.md）"
    text = script.read_text(encoding="utf-8", errors="replace")
    pieces = ""
    if PIECES_ROOT.exists():
        mp4s = sorted(PIECES_ROOT.rglob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)[:1]
        for m in mp4s:
            pieces = f"{m.name} {fmt_size(m.stat().st_size)} {probe_duration(m) or '?'}s"
    prompt = (
        f"脚本文件：{script.name}\n对应成片：{pieces or '（还没成片）'}\n\n"
        f"脚本正文（截取）：\n{truncate(text, 4200)}\n\n"
        "按系统提示的 11 行格式打分。"
    )
    raw = llm(prompt, system=OPS_RUBRIC_SYSTEM, num_predict=700, temperature=0.3)
    scores, reasons = _score_from_text(raw)
    if len(scores) < 5:
        return (f"# 评测打分（本地模型初评）\n\n脚本：{script.name}\n\n"
                f"模型输出格式不达标，原文如下（可再点一次）：\n\n{truncate(raw, 1200)}")
    rows = ["| 维度 | 分 | 理由 |", "|---|---|---|"]
    for key, label in DIMS:
        if key in scores:
            rows.append(f"| {key} {label} | {scores[key]:g} | {reasons.get(key,'')} |")
    total = sum(scores[k] for k in scores) / len(scores) * 2
    calibrated = round(total * 0.85, 2)
    pred = re.search(r"预测\s*[=:：]\s*(.+)", raw)
    imp = re.search(r"改进\s*[=:：]\s*(.+)", raw)
    out = [f"# 评测打分（本地模型初评）", "", f"脚本：{script.name}", f"成片：{pieces or '（还没成片）'}", ""]
    out += rows
    out += ["", f"**综合分 {total:.1f} / 10**（七项平均 ×2）→ 应用项目校准 ×0.85 = **{calibrated:.2f}**", ""]
    if pred:
        out.append(f"预测：{pred.group(1).strip()}")
    if imp:
        out.append("改进：" + imp.group(1).strip())
    out += ["", "> 本地 7B 初评，只做初筛：它打分会偏高（历史 composite 多在 5–6.5），看排序和理由，不看绝对分。最终以发布后 T+3 数据复盘为准。"]
    return "\n".join(out)


def _newest(pattern):
    files = [p for p in MANUAL_ROOT.glob(pattern) if p.is_file()]
    return max(files, key=lambda p: p.stat().st_mtime) if files else None


def op_hot():
    queries = ["攀岩 新手 入门 2026", "攀岩 顶绳 教学 视频 推荐", "攀岩 装备 新手 必买"]
    parts = []
    for q in queries:
        parts.append(web_search(q, 5))
    raw = "\n\n".join(parts)
    prompt = (
        "下面是最近的搜索结果（标题+摘要）。请提炼 5 个适合「攀岩新手技术分享」账号的选题，"
        "每个写：标题（≤18 字，口语，带痛点或数字）+ 一句钩子（前 3 秒说什么）+ 依据哪条结果。"
        "不要讲传统攀、不要讲课程与教学资质。\n\n" + truncate(raw, 5000)
    )
    out = llm(prompt, num_predict=700, temperature=0.7)
    return f"# 热点选题（联网搜索 + 本地模型提炼）\n\n{out}\n\n---\n搜索原始结果：\n{truncate(raw, 2500)}"


def _num_lines(md_file, keys, want=14):
    """从复盘 md 里挑“表格行/短数字行”，去掉大段叙述"""
    rows, shorts = [], []
    try:
        for ln in md_file.read_text(encoding="utf-8", errors="replace").splitlines():
            s = ln.strip()
            if not s or len(s) > 95 or not re.search(r"\d", s):
                continue
            if not any(k in s for k in keys) and not s.startswith("|"):
                continue
            s2 = s.lstrip("-").strip()
            if s.startswith("|"):
                rows.append(s2)
            elif len(s) <= 60:
                shorts.append(s2)
            if len(rows) + len(shorts) >= want * 2:
                break
    except Exception:
        pass
    out = rows[:want - min(len(shorts), 4)] + shorts[:4]
    return out[:want]


def op_account():
    lines = ["# 账号体检（本地数据快照）", ""]
    for label, pat in (("抖音", "data/douyin/dy_works_*.json"), ("小红书", "data/xiaohongshu/xhs_notes_*.json")):
        f = _latest_snapshot(pat)
        if f:
            days = (time.time() - f.stat().st_mtime) / 86400
            flag = "⚠️ 已超过 3 天，先点「刷新数据」" if days > 3 else "✅ 新鲜"
            lines.append(f"> {label}原始快照 {f.name}（{days:.1f} 天前）{flag}")
    lines.append("")
    dy = _newest("复盘_抖音全量数据_*.md")
    if dy:
        picked = _num_lines(dy, ("总播放", "中位", "划走率", "点赞", "收藏", "分享", "吸粉", "长尾", "类型", "绳结", "科普"))
        lines += [f"## 抖音（{dy.name}）"] + [f"- {ln}" for ln in picked] + [""]
    xhs = _newest("小红书数据报告_*.md")
    if xhs:
        picked = _num_lines(xhs, ("总观看", "中位", "藏率", "享率", "增量", "攀岩"))
        lines += [f"## 小红书（{xhs.name}）"] + [f"- {ln}" for ln in picked] + [""]
    n_pdf = len(list(DELIVERY_ROOT.glob("*.pdf"))) if DELIVERY_ROOT.exists() else 0
    n_mp4 = len(list(PIECES_ROOT.rglob("*.mp4"))) if PIECES_ROOT.exists() else 0
    lines += ["## 库存", f"- 成片 {n_mp4} 个 / 待发 PDF {n_pdf} 份", ""]
    if not dy and not xhs:
        lines.append("（还没抓到数据；先说「抓抖音数据」我跑抓取脚本）")
    return "\n".join(lines)


def _run_capture(script_name, args, out_glob):
    script = ROOT / "tools" / script_name
    if not script.exists():
        return f"没找到抓取脚本：{script}"
    env = dict(os.environ)
    env["PYTHONPATH"] = r"C:\Users\JF\.dsh\pylibs"
    env["PYTHONIOENCODING"] = "utf-8"
    try:
        p = subprocess.run([sys.executable, str(script)] + args, capture_output=True,
                           timeout=480, env=env, cwd=str(ROOT))
    except subprocess.TimeoutExpired:
        return f"抓取超时（>480s）：{script_name}。可能是登录态失效，需要先手动登录一次。"
    out = (p.stdout or b"").decode("utf-8", "replace")
    err = (p.stderr or b"").decode("utf-8", "replace")
    latest = ""
    hits = sorted(ROOT.glob(out_glob), key=lambda p: p.stat().st_mtime, reverse=True)
    if hits:
        f = hits[0]
        latest = f"{f.name}（{time.strftime('%m-%d %H:%M', time.localtime(f.stat().st_mtime))}，{fmt_size(f.stat().st_size)}）"
    tail = "\n".join([ln for ln in out.strip().splitlines() if ln.strip()][-12:])
    return (f"抓取结束 exit={p.returncode}\n最新文件：{latest or '（没找到输出 json）'}\n"
            f"输出尾部：\n{tail}\n" + (f"\n[stderr]\n{truncate(err, 600)}" if err.strip() else ""))


def _latest_snapshot(glob_pat):
    hits = sorted(ROOT.glob(glob_pat), key=lambda x: x.stat().st_mtime, reverse=True)
    return hits[0] if hits else None


def op_refresh():
    a = _run_capture("dy_review_windows.py", ["--headless"], "data/douyin/dy_works_*.json")
    b = _run_capture("xhs_login.py", ["--headless", "--timeout", "40"], "data/xiaohongshu/xhs_notes_*.json")
    out = ["# 数据已联网刷新（这一轮抓的才是现在）", "", "## 抖音", a, "", "## 小红书", b, "",
           "## 快照时间"]
    for label, pat in (("抖音", "data/douyin/dy_works_*.json"), ("小红书", "data/xiaohongshu/xhs_notes_*.json")):
        f = _latest_snapshot(pat)
        if f:
            out.append(f"- {label}：{f.name}（{time.strftime('%Y-%m-%d %H:%M', time.localtime(f.stat().st_mtime))}）")
    out += ["", "接下来：点「账号体检」看指标，或点「评测打分」重排；数据类按钮都会联网。"]
    return "\n".join(out)


def op_capture_douyin():
    return "# 抓抖音数据（会自己开无头浏览器，约 1 分钟）\n\n" + _run_capture(
        "dy_review_windows.py", ["--headless"], "data/douyin/dy_works_*.json")


def op_capture_xhs():
    return "# 抓小红书数据（会自己开无头浏览器，约 1 分钟）\n\n" + _run_capture(
        "xhs_login.py", ["--headless", "--timeout", "40"], "data/xiaohongshu/xhs_notes_*.json")



# ===== 零成本模板（纯规则，不调模型）=====
TAG_POOL = ["#攀岩", "#野攀", "#顶绳", "#攀岩新手", "#攀岩装备", "#攀岩教学", "#户外攀岩", "#野攀从0到结组"]


def _op_topic(text=""):
    t = (text or "").strip()
    if t:
        return t
    for key in ("逐步脚本", "视频脚本"):
        fs = sorted(MANUAL_ROOT.glob(f"*{key}*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
        if fs:
            md = fs[0].read_text(encoding="utf-8", errors="replace")
            m = re.search(r"一句话[：:]\s*(.+)", md)
            if m:
                return m.group(1).strip()[:40]
    return ""


def op_titles(text=""):
    t = _op_topic(text)
    if not t:
        return "先在输入框写一句选题（例：顶绳建站为什么是两个点），再点这个按钮。"
    forms = [
        (f"{t}，一个数字就能记住", "数字钩子"),
        (f"{t}：错一步，整套白练", "后果钩子"),
        (f"{t}，90% 的人第一步就做错", "避坑钩子"),
        (f"{t}，官方只推荐一种", "权威钩子"),
        (f"{t}，最容易被忽略的就是这一步", "补漏钩子"),
        (f"{t}怎么选？两个都试过才知道", "对比钩子"),
        (f"{t}，新手最容易踩的 3 个坑", "清单钩子"),
        (f"{t}，教练不会主动讲的那句话", "秘密钩子"),
        (f"{t}：3 分钟看懂，别再花冤枉钱", "省钱钩子"),
        (f"{t}，看完就知道差在哪", "悬念钩子"),
    ]
    out = [f"# 标题 10 条（模板打底，把「数字/后果」换成你真的有的）", f"选题：{t}", ""]
    for i, (s, tag) in enumerate(forms, 1):
        out.append(f"{i:>2}. {s}   ← {tag}（{len(s)} 字）")
    out += ["", "挑 1 条做标题，另外 2 条可以放进简介或评论区；标题里不要出现机构名和外文。"]
    return "\n".join(out)


def op_platform(text=""):
    t = _op_topic(text)
    if not t:
        return "先在输入框写一句选题（例：顶绳建站为什么是两个点），再点这个按钮。"
    tags6 = " ".join(TAG_POOL[:5] + ["#野攀从0到结组"])
    tags10 = " ".join(TAG_POOL + ["#攀岩技巧", "#攀岩入门"])
    tags5 = " ".join(["#攀岩", "#野攀", "#攀岩教学", "#顶绳", "#野攀从0到结组"])
    out = [f"# 四平台发布包（模板生成，不调模型）", f"选题：{t}", "",
           "## 抖音", f"标题（3 选 1）：",
           f"1. {t}，一个数字就能记住",
           f"2. {t}，90% 的人第一步就做错",
           f"3. {t}：错一步，整套白练",
           "简介（2 行，第一行说「你会踩的坑」，第二行给一个动作）：",
           f"{t}——先说结论：最省事的做法往往最不稳。",
           "你是哪种？评论区说一句，我下一条按你们问得最多的拍。",
           f"标签：{tags6}", "",
           "## 小红书", "标题（≤20 字）：",
           f"① 新手别乱来：{t}",
           f"② {t}，看完少走一年弯路",
           "正文（第一人称 + 分点 + 结尾互动）：",
           f"最近在岩场被问最多的就是「{t}」。",
           "我把踩过的坑写下来，能救一个是一个：",
           "1. 先看清楚东西长什么样，再动手；",
           "2. 只做一件事，做完再检查一遍；",
           "3. 不确定就问教练，别在岩壁上试第一次。",
           "你们第一次做的时候卡在哪一步？评论区告诉我。",
           f"标签（10 个）：{tags10}", "",
           "## 视频号", f"标题：{t}，新手最容易忽略的一步",
           "简介：一分钟讲清一件事，看完就能上手；不确定的，跟教练现场学。",
           f"标签（5 个）：{tags5}", "",
           "## 公众号", f"标题：{t}——把这一步做对，后面都顺了",
           "摘要：一篇讲透，配图和步骤都给你；文末有一个小问题，欢迎留言。",
           f"标签（5 个）：{tags5}", "",
           "## 发之前自检",
           "- [ ] 标题前 4 个字是关键词",
           "- [ ] 标题里有数字或后果",
           "- [ ] 结尾有一个「下一步动作」（提问/投票/评论区报数）",
           "- [ ] 没有微信 / 二维码 / 电话",
           "- [ ] 台词里没有机构名和外文",
           "- [ ] 说了「跟教练练」",
           ]
    return "\n".join(out)


def op_skeleton(text=""):
    t = _op_topic(text)
    if not t:
        return "先在输入框写一句选题（例：顶绳建站为什么是两个点），再点这个按钮。"
    rows = [
        ("S0", "冷开场", "0:00–0:05", "最危险/最反常的那一下，不解释，拍清一个动作"),
        ("S1", "定调", "0:05–0:20", "一句话说清这一期只讲什么；手先指东西，再指位置"),
        ("S2", "是什么", "0:20–0:40", "东西长什么样、有几个部分，特写 + 全景各一"),
        ("S3", "做法①", "0:40–1:00", "第一步，一镜到底，手部占画面 70%"),
        ("S4", "做法②", "1:00–1:20", "第二步，接上一步别切太碎"),
        ("S5", "做法③", "1:20–1:40", "最后一步 + 收口检查（看一眼锁门/绳尾）"),
        ("S6", "做错会怎样", "1:40–2:00", "错误演示只用手比划，不上真装备"),
        ("S7", "优缺点", "2:00–2:20", "两条优点 + 一条缺点，缺点要给出替代做法"),
        ("S8", "什么时候用", "2:20–2:35", "场景对照：日常 / 教学 / 临时，各一句"),
        ("S9", "收尾", "2:35–2:50", "下一步是什么 + 下期钩子 + 「跟教练练」"),
    ]
    out = [f"# 脚本骨架（模板打底，填完画面就能拍）", f"选题：{t}", "",
           "一句话：这一期只讲一件事——「{}」。".format(t), "",
           "| 格 | 这一步 | 时间 | 画面怎么拍 | 台词方向 |",
           "|---|---|---|---|---|"]
    for g, name, tspan, shot in rows:
        out.append(f"| {g} | {name} | {tspan} | {shot} | 一句口语，说人话，不堆机构名 |")
    out += ["", "填空提示：S2 说明「有几部分」；S3–S5 只讲动作，不讲历史；S6 别演真危险；S9 一定给下期钩子。",
            "", "时长按 3.8 字/秒算：口播 400 字 ≈ 105 秒，加静音镜头 ≈ 2:30。"]
    return "\n".join(out)


OPS = {
    "成片盘点": op_pieces,
    "素材盘点": op_materials,
    "术语自检": op_terms,
    "待发清单": op_pending,
    "评测打分": op_score,
    "热点选题": op_hot,
    "账号体检": op_account,
    "抓抖音数据": op_capture_douyin,
    "抓小红书数据": op_capture_xhs,
    "刷新数据": op_refresh,
    "标题10条": op_titles,
    "四平台文案": op_platform,
    "脚本骨架": op_skeleton,
}


class Handler(BaseHTTPRequestHandler):
    server_version = "LocalAgent/1.0"

    def log_message(self, fmt, *args):
        pass

    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            return self._send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
        if self.path == "/api/status":
            try:
                models = http_json(f"{OLLAMA_BASE}/api/tags", timeout=5).get("models", [])
                names = [m["name"] for m in models]
            except Exception:
                names = []
            return self._send(200, json.dumps({"ok": True, "model": _session["model"], "models": ALLOWED_MODELS,
                                               "installed": names, "port": WEB_PORT}, ensure_ascii=False))
        if self.path == "/api/ops/list":
            return self._send(200, json.dumps({"ok": True, "ops": list(OPS.keys())}, ensure_ascii=False))
        if self.path == "/api/reset":
            _session["messages"] = [{"role": "system", "content": SYSTEM_PROMPT}]
            return self._send(200, json.dumps({"ok": True}, ensure_ascii=False))
        return self._send(404, "not found", "text/plain; charset=utf-8")

    def do_POST(self):
        n = int(self.headers.get("Content-Length", "0"))
        try:
            body = json.loads(self.rfile.read(n).decode("utf-8")) if n else {}
        except Exception:
            body = {}
        if self.path == "/api/task":
            text = (body.get("text") or "").strip()
            if re.search(r"联网|最新|现在|今年|官网|政策|规则|价格|多少钱|新闻|热搜|查一下|搜一下", text):
                try:
                    hits = web_search(text[:60], n=5)
                except Exception as e:
                    hits = f"（联网检索失败：{e}）"
                text = f"【刚联网检索到的资料，回答时以它为准，别编】\n{hits}\n\n【问题】\n{text}"
            if not text:
                return self._send(200, json.dumps({"ok": False, "reply": "空输入"}, ensure_ascii=False))
            auto = bool(body.get("auto", True))
            if body.get("model"):
                _session["model"] = body["model"]
            try:
                result = run_task(text, auto=auto)
            except Exception as e:
                result = {"ok": False, "reply": f"出错了：{e}"}
            return self._send(200, json.dumps(result, ensure_ascii=False))
        if self.path == "/api/ops/list":
            return self._send(200, json.dumps({"ok": True, "ops": list(OPS.keys())}, ensure_ascii=False))
        if self.path == "/api/ops/run":
            name = (body.get("name") or "").strip()
            fn = OPS.get(name)
            if not fn:
                return self._send(200, json.dumps({"ok": False, "reply": f"没有这个操作：{name}"}, ensure_ascii=False))
            try:
                try:
                    text = fn(body.get("text") or "")
                except TypeError:
                    text = fn()
            except Exception as e:
                text = f"执行出错：{e}"
            return self._send(200, json.dumps({"ok": True, "title": name, "reply": text}, ensure_ascii=False))
        if self.path == "/api/approve":
            # 简化：确认后按原参数执行，并把结果交给模型继续
            name = body.get("tool")
            args = body.get("args") or {}
            result = exec_tool(name, args)
            _session["messages"].append({"role": "tool", "content": truncate(result, 6000), "tool_name": name})
            try:
                result2 = run_task("（刚执行完你上一步要做的工具，继续）", auto=True)
            except Exception as e:
                result2 = {"ok": False, "reply": f"继续时出错：{e}"}
            return self._send(200, json.dumps({"ok": True, "executed": truncate(result, 800), **result2},
                                              ensure_ascii=False))
        return self._send(404, "not found", "text/plain; charset=utf-8")


def main():
    print("=" * 60)
    print("  本地 AI 操作台")
    print("  正在准备本地 Ollama（11437 端口，只占用 30HX）…")
    free_main_ollama_vram()
    if not ensure_ollama():
        print("  !! Ollama 没起来，请检查 ollama.exe 是否存在")
        return 1
    print("  Ollama OK → 加载页面 http://127.0.0.1:%d" % WEB_PORT)
    srv = ThreadingHTTPServer(("127.0.0.1", WEB_PORT), Handler)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
