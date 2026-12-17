# -*- coding: utf-8 -*-
"""把 data/ 下的新快照推到 GitHub —— 不依赖 git，纯 urllib 调 GitHub REST API。

用法：
    python tools/push_to_github.py                # 正常推送
    python tools/push_to_github.py --dry-run      # 只列出会推送哪些文件
    python tools/push_to_github.py --message "…"  # 自定义提交信息

Token 读取顺序（取到第一个非空的）：
    1) 环境变量 GITHUB_TOKEN
    2) %USERPROFILE%\\.jfcs\\github_token.txt      ← 推荐，token 不落进仓库
    3) <仓库根>\\.github_token

配置：<仓库根>\\data\\github_sync.json
    {"owner": "JFClimbing", "repo": "jfclimbing-content-system",
     "branch": "main", "include": ["data"], "exclude": []}

实现说明：用 Git Data API 一次性提交（blobs → tree → commit → 移动 ref），
所以整次同步只有 1 个 commit。推送前先比对远端 blob sha，没有变更就直接跳过。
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

# Windows 控制台默认是 GBK，打 emoji 会 UnicodeEncodeError。强制 UTF-8 输出。
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = "https://api.github.com"
UA = "jfcs-weekly-sync/1.0"

DEFAULT_CFG = {
    "owner": "JFClimbing",
    "repo": "jfclimbing-content-system",
    "branch": "main",
    "include": ["data"],
    "exclude": [],
}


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


def api(method, path, token, payload=None):
    url = API + path
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Authorization", "Bearer " + token)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", UA)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            raw = r.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise RuntimeError("HTTP %s %s %s -> %s" % (e.code, method, path, detail[:400]))
    except urllib.error.URLError as e:
        raise RuntimeError("网络错误 %s %s -> %s" % (method, path, e.reason))


def blob_sha(data):
    """Git 的 blob 对象 id = sha1("blob <len>\\0" + content)，用它判断文件有没有变。"""
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def collect(include, exclude):
    out = {}
    for rel in include:
        p = os.path.join(ROOT, rel)
        if os.path.isfile(p):
            out[rel.replace("\\", "/")] = p
        elif os.path.isdir(p):
            for dirpath, _dirnames, filenames in os.walk(p):
                for fn in filenames:
                    fp = os.path.join(dirpath, fn)
                    key = os.path.relpath(fp, ROOT).replace("\\", "/")
                    out[key] = fp
        else:
            print("  (跳过不存在的路径 %s)" % rel)
    for e in exclude:
        out.pop(e.replace("\\", "/"), None)
    return out


def main():
    args = sys.argv[1:]
    dry = "--dry-run" in args
    msg = "chore(data): 每周抖音数据同步 %s" % time.strftime("%Y-%m-%d %H:%M")
    if "--message" in args:
        msg = args[args.index("--message") + 1]

    cfg = dict(DEFAULT_CFG)
    cfg_path = os.path.join(ROOT, "data", "github_sync.json")
    if os.path.exists(cfg_path):
        with io.open(cfg_path, encoding="utf-8") as f:
            cfg.update(json.load(f))

    token = load_token()
    if not token:
        print("❌ 没找到 GitHub Token，无法推送。")
        print("   任选一种方式提供（推荐第 1 种，token 不会进聊天记录）：")
        print("   1) 建目录并把 token 写进文件：")
        print("        %s" % os.path.join(os.path.expanduser("~"), ".jfcs", "github_token.txt"))
        print("   2) 设环境变量 GITHUB_TOKEN")
        print("   3) 建文件 <仓库根>\\.github_token")
        print("   生成 token： https://github.com/settings/personal-access-tokens/new")
        print("        仓库选 %s/%s，权限 Contents = Read and write" % (cfg["owner"], cfg["repo"]))
        return 2

    files = collect(cfg["include"], cfg.get("exclude", []))
    if not files:
        print("❌ 没有收集到任何文件（检查 data/github_sync.json 的 include）")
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
    for path in sorted(files):
        with open(files[path], "rb") as f:
            data = f.read()
        sha = blob_sha(data)
        if path not in remote:
            added.append((path, data))
        elif remote[path] != sha:
            changed.append((path, data))

    print("📦 本地 %d 个文件 / 远端 %d 个 blob（%s@%s）"
          % (len(files), len(remote), cfg["repo"], branch))
    for path, _ in added:
        print("  + %s" % path)
    for path, _ in changed:
        print("  ~ %s" % path)

    if not added and not changed:
        print("✅ 远端已是最新，无需推送。")
        return 0
    if dry:
        print("（dry-run，未推送）")
        return 0

    entries = []
    for path, data in added + changed:
        b = api("POST", "%s/git/blobs" % repo, token,
                {"content": base64.b64encode(data).decode("ascii"), "encoding": "base64"})
        entries.append({"path": path, "mode": "100644", "type": "blob", "sha": b["sha"]})
        print("  ↑ %s" % path)

    new_tree = api("POST", "%s/git/trees" % repo, token,
                   {"base_tree": base_tree, "tree": entries})
    new_commit = api("POST", "%s/git/commits" % repo, token,
                     {"message": msg, "tree": new_tree["sha"], "parents": [parent]})
    api("PATCH", "%s/git/refs/heads/%s" % (repo, branch), token,
        {"sha": new_commit["sha"], "force": False})

    print("✅ 已推送 %d 个文件 → commit %s" % (len(entries), new_commit["sha"][:10]))
    print("   %s" % new_commit.get("html_url", ""))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as e:
        print("❌ %s" % e)
        sys.exit(1)
