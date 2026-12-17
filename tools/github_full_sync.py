# -*- coding: utf-8 -*-
"""把「骄峰运营」的全部运营数据 + 复盘文档 + 复现脚本同步到 GitHub。

和 tools/push_to_github.py 的区别：
  - 那边只推 data/（每周例行）；
  - 这边按白名单采集全套：data / ops-manual / workspace 文档 / predictions /
    figures / blog / scripts / skills / 野攀拍摄_可发微信(PDF) / tools 脚本 / 根目录文档。
  - 敏感目录（.auth*）、大视频、node_modules、大体积第三方参考资料 一律跳过。

用法：
    python tools/github_full_sync.py --dry-run        # 先看会推哪些文件
    python tools/github_full_sync.py --message "…"    # 正式推送

Token 读取顺序（与 push_to_github.py 相同）：
    1) 环境变量 GITHUB_TOKEN
    2) %USERPROFILE%\\.jfcs\\github_token.txt      ← 推荐
    3) <仓库根>\\.github_token

配置沿用 data/github_sync.json 里的 owner/repo/branch。
"""
import base64
import hashlib
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"
UA = "jfcs-full-sync/1.0"
MAX_FILE_MB = 20

# ---------------------------------------------------------------- 白名单
ROOT_FILES = [
    "README.md", ".gitignore", "index.html", "电脑端复现指南.md",
    "DSH技能部署与变更记录.md", "内容生产流程：标题 + 封面先行 v1",
]
INCLUDE_DIRS = [
    "ops-manual", "figures", "blog", "scripts", "skills", "samples", "docs",
    "workspace/predictions", "data", "野攀拍摄_可发微信",
]
INCLUDE_GLOBS = [
    "workspace/*.md", "workspace/*.json", "workspace/.cheat-state.json",
    "tools/*.py", "tools/*.ps1", "tools/*.cmd", "tools/*.md",
    "tools/local_agent/*", "tools/ollama/*", "tools/recorder/*", "tools/kn_converter/*",
]
# 只收文档型文件的目录（PDF/截图等大二进制或第三方版权材料不推）
ONLY_EXT = {
    "野攀拍摄_可发微信": {".pdf", ".md", ".docx", ".xlsx"},
    "data/references": {".md", ".txt", ".json", ".tsv", ".csv"},
}
BAD_EXTS = {
    ".mp4", ".mov", ".heic", ".zip", ".exe", ".dll", ".pth", ".bin", ".onnx",
    ".ckpt", ".pyc", ".wav", ".m4a", ".part", ".iso", ".msi", ".7z", ".rar",
}
BAD_SEGMENTS = {".auth", "node_modules", "__pycache__", ".git", ".venv", "venv"}
SECRET_NAMES = {".github_token", "github_token.txt", ".cheat-secrets.json"}


def is_bad_path(rel):
    parts = rel.replace("\\", "/").split("/")
    for p in parts:
        if p.lower().startswith(".auth"):
            return True
        if p in BAD_SEGMENTS:
            return True
    if parts[-1] in SECRET_NAMES:
        return True
    return False


def collect():
    out = {}
    def add(abs_path, rel):
        rel = rel.replace("\\", "/")
        if is_bad_path(rel):
            return
        if not os.path.isfile(abs_path):
            return
        ext = os.path.splitext(abs_path)[1].lower()
        if ext in BAD_EXTS:
            return
        for pref, allowed in ONLY_EXT.items():
            if rel.startswith(pref + "/") and ext not in allowed:
                return
        try:
            size = os.path.getsize(abs_path)
        except OSError:
            return
        if size > MAX_FILE_MB * 1024 * 1024:
            return
        out[rel] = (abs_path, size)

    for f in ROOT_FILES:
        add(os.path.join(ROOT, f), f)
    for d in INCLUDE_DIRS:
        base = os.path.join(ROOT, d)
        if not os.path.isdir(base):
            continue
        for dp, _dn, fn in os.walk(base):
            for f in fn:
                ap = os.path.join(dp, f)
                add(ap, os.path.relpath(ap, ROOT))
    import glob as _glob
    for g in INCLUDE_GLOBS:
        for ap in _glob.glob(os.path.join(ROOT, g)):
            if os.path.isfile(ap):
                add(ap, os.path.relpath(ap, ROOT))
            else:
                for dp, _dn, fn in os.walk(ap):
                    for f in fn:
                        add(os.path.join(dp, f), os.path.relpath(os.path.join(dp, f), ROOT))
    return out


def load_token():
    t = os.environ.get("GITHUB_TOKEN")
    if t and t.strip():
        return t.strip()
    for p in (os.path.join(os.path.expanduser("~"), ".jfcs", "github_token.txt"),
              os.path.join(ROOT, ".github_token")):
        if os.path.exists(p):
            with io.open(p, encoding="utf-8-sig") as f:
                t = f.read().strip()
            if t:
                return t
    return None


def api(method, path, token, payload=None, tries=3):
    url = API + path
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    last = None
    for i in range(tries):
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header("Authorization", "Bearer " + token)
        req.add_header("Accept", "application/vnd.github+json")
        req.add_header("X-GitHub-Api-Version", "2022-11-28")
        req.add_header("User-Agent", UA)
        if body is not None:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read()
                return json.loads(raw.decode("utf-8")) if raw else {}
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            last = "HTTP %s %s %s -> %s" % (e.code, method, path, detail[:300])
            if e.code in (403, 429, 500, 502, 503, 504) and i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise RuntimeError(last)
        except urllib.error.URLError as e:
            last = "网络错误 %s %s -> %s" % (method, path, e.reason)
            if i < tries - 1:
                time.sleep(3 * (i + 1))
                continue
            raise RuntimeError(last)
    raise RuntimeError(last)


def blob_sha(data):
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    msg = "chore(data): 全量运营数据与复盘文档同步 %s" % time.strftime("%Y-%m-%d %H:%M")
    if "--message" in args:
        msg = args[args.index("--message") + 1]

    cfg = {"owner": "JFClimbing", "repo": "jfclimbing-content-system", "branch": "main"}
    cfgp = os.path.join(ROOT, "data", "github_sync.json")
    if os.path.exists(cfgp):
        with io.open(cfgp, encoding="utf-8") as f:
            cfg.update(json.load(f))

    files = collect()
    total = sum(s for _a, s in files.values())
    print("本地待同步：%d 个文件，%.1f MB（单文件上限 %d MB）" % (len(files), total / 1e6, MAX_FILE_MB))
    tops = {}
    for rel, (_a, s) in files.items():
        k = rel.split("/")[0]
        t = tops.setdefault(k, [0, 0])
        t[0] += 1
        t[1] += s
    for k, (n, s) in sorted(tops.items(), key=lambda x: -x[1][1]):
        print("  %-22s %5d 个文件  %7.1f MB" % (k, n, s / 1e6))

    token = load_token()
    if not token:
        print("\n❌ 没找到 GitHub Token。需要你先放好 token 才能推送。")
        print("   推荐：新建 %s 并把 token 写进去（一行，不要带空格）"
              % os.path.join(os.path.expanduser("~"), ".jfcs", "github_token.txt"))
        print("   或设环境变量 GITHUB_TOKEN；或建 <仓库根>\\.github_token")
        print("   生成 token： https://github.com/settings/personal-access-tokens/new")
        print("        仓库选 %s/%s，权限 Contents = Read and write" % (cfg["owner"], cfg["repo"]))
        if dry:
            return 0
        return 2

    repo = "/repos/%s/%s" % (cfg["owner"], cfg["repo"])
    info = api("GET", repo, token)
    branch = cfg.get("branch") or info.get("default_branch", "main")
    ref = api("GET", "%s/git/ref/heads/%s" % (repo, branch), token)
    parent = ref["object"]["sha"]
    base_tree = api("GET", "%s/git/commits/%s" % (repo, parent), token)["tree"]["sha"]
    tree = api("GET", "%s/git/trees/%s?recursive=1" % (repo, base_tree), token)
    remote = {e["path"]: e["sha"] for e in tree.get("tree", []) if e.get("type") == "blob"}

    added, changed = [], []
    for rel in sorted(files):
        ap, _ = files[rel]
        with open(ap, "rb") as f:
            data = f.read()
        sha = blob_sha(data)
        if rel not in remote:
            added.append((rel, data))
        elif remote[rel] != sha:
            changed.append((rel, data))

    print("\n远端 %d 个 blob；新增 %d，修改 %d，未变 %d"
          % (len(remote), len(added), len(changed), len(files) - len(added) - len(changed)))
    by_top = {}
    for rel, _d in added + changed:
        k = rel.split("/")[0]
        by_top[k] = by_top.get(k, 0) + 1
    for k, n in sorted(by_top.items(), key=lambda x: -x[1]):
        print("  %-22s +/~ %d" % (k, n))
    if "--verbose" in args:
        for rel, _d in added:
            print("  + %s" % rel)
        for rel, _d in changed:
            print("  ~ %s" % rel)
    if not added and not changed:
        print("✅ 远端已是最新。")
        return 0
    if dry:
        print("（dry-run，未推送）")
        return 0

    def make_blob(item):
        rel, data = item
        b = api("POST", "%s/git/blobs" % repo, token,
                {"content": base64.b64encode(data).decode("ascii"), "encoding": "base64"})
        return {"path": rel, "mode": "100644", "type": "blob", "sha": b["sha"]}

    entries = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        for i, e in enumerate(ex.map(make_blob, added + changed), 1):
            entries.append(e)
            if i % 25 == 0 or i == len(added) + len(changed):
                print("  ↑ %d/%d" % (i, len(entries)), flush=True)

    new_tree = api("POST", "%s/git/trees" % repo, token,
                   {"base_tree": base_tree, "tree": entries})
    new_commit = api("POST", "%s/git/commits" % repo, token,
                     {"message": msg, "tree": new_tree["sha"], "parents": [parent]})
    api("PATCH", "%s/git/refs/heads/%s" % (repo, branch), token,
        {"sha": new_commit["sha"], "force": False})
    print("✅ 已推送 %d 个文件 → commit %s" % (len(entries), new_commit["sha"][:10]))
    print("   https://github.com/%s/%s" % (cfg["owner"], cfg["repo"]))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as e:
        print("❌ %s" % e)
        sys.exit(1)
