# -*- coding: utf-8 -*-
"""不依赖 web_search 配额的抓取工具：DuckDuckGo HTML 搜索 + 页面正文提取。
用法：
  python webgrab.py search "top rope anchor two bolts" [N]
  python webgrab.py fetch  "<url>" [outfile] [maxchars]
"""
import sys, re, ssl, urllib.request, urllib.parse, html, os

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE


def get(url, timeout=45):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    })
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        raw = r.read()
    for enc in ("utf-8", "gbk", "latin-1"):
        try:
            return raw.decode(enc)
        except Exception:
            pass
    return raw.decode("utf-8", "ignore")


def text_of(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?is)<br\s*/?>", "\n", h)
    h = re.sub(r"(?is)</(p|div|li|h[1-6]|tr)>", "\n", h)
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    h = html.unescape(h)
    h = re.sub(r"[ \t\xa0]+", " ", h)
    h = re.sub(r"\n\s*\n\s*\n+", "\n\n", h)
    return "\n".join(l.strip() for l in h.split("\n") if l.strip())


def search(q, n=10):
    url = "https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(q)
    h = get(url)
    out = []
    for m in re.finditer(r'(?is)<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>', h):
        href = html.unescape(m.group(1))
        if "uddg=" in href:
            href = urllib.parse.unquote(re.search(r"uddg=([^&]+)", href).group(1))
        title = text_of(m.group(2))
        if href.startswith("http"):
            out.append((title, href))
        if len(out) >= n:
            break
    for i, (t, u) in enumerate(out):
        print("[%d] %s\n    %s" % (i, t, u))
    if not out:
        print("NO_RESULTS (len=%d)" % len(h))


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "search"
    if mode == "search":
        search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10)
    else:
        u = sys.argv[2]
        out = sys.argv[3] if len(sys.argv) > 3 else None
        mx = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
        t = text_of(get(u))[:mx]
        if out:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write("SOURCE URL: %s\n%s\n%s" % (u, "=" * 65, t))
            print("OK -> %s (%d chars)" % (out, len(t)))
        else:
            print(t)


if __name__ == "__main__":
    main()
