# 每周五自动同步数据到 GitHub

**建立于** 2026-10-11 ｜ **状态**：流程已就绪，**等待放入 GitHub Token**（见下）

## 它做什么

每周五 21:00，Windows 计划任务 `JFCS-每周五数据同步到GitHub` 会跑 `tools/weekly_sync.ps1`：

1. **抓数据** — `tools/dy_review_windows.py --auto` 打开抖音创作者中心，反复滚动抓全部作品，
   存成 `data/douyin/dy_works_<日期>.json`，然后打印全量表格、与上一份快照做增量、并自动对答案。
2. **推 GitHub** — `tools/push_to_github.py` 把 `data/` 下**有变化**的文件一次提交到
   `JFClimbing/jfclimbing-content-system` 的 `main` 分支。用 GitHub 的 Git Data API，
   **不需要装 git**；整次同步只产生 1 个 commit；没有变更就直接跳过。

抓取失败（多半是抖音登录态过期）**不会**阻止推送：已有数据照样上传，日志里会提示去扫码。
脚本结束时会返回正确退出码（全成功 0 / 有失败 1），可在任务计划程序里看到结果。

## 文件

| 文件 | 作用 |
|---|---|
| `tools/weekly_sync.ps1` | 编排脚本：抓取 → 推送。计划任务调的就是它 |
| `tools/push_to_github.py` | 纯标准库走 GitHub REST API 推送，不依赖 git |
| `data/github_sync.json` | 配置：推哪些目录/文件（默认整个 `data/`） |
| `logs/weekly_sync_<日期>.log` | 每次运行的完整日志 |

## ⚠️ 必须先做：放一个 GitHub Token

`tools/push_to_github.py` 按顺序找 token，取到第一个就用：

1. 环境变量 `GITHUB_TOKEN`
2. **`C:\Users\JF\.jfcs\github_token.txt`** ← 推荐（在仓库外，不会误提交）
3. `<仓库根>\.github_token`

**生成方式**：打开 https://github.com/settings/personal-access-tokens/new

- **Repository access** → Only select repositories → `JFClimbing/jfclimbing-content-system`
- **Permissions → Repository permissions → Contents = Read and write**
- 有效期建议 1 年，到期后重新生成并覆盖下面的文件

存 token（一条命令，token 不经过聊天记录、也不进仓库）：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.jfcs" | Out-Null
Set-Content "$env:USERPROFILE\.jfcs\github_token.txt" "在这里粘贴你的 token" -Encoding ascii -NoNewline
```

验证（`--dry-run` 只列出会推送哪些文件，不会真的提交）：

```powershell
& "C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" `
  "C:\Users\JF\Desktop\jfclimbing-content-system\tools\push_to_github.py" --dry-run
```

看到 `+ data/douyin/dy_works_2026-10-11.json` 之类的清单就是成功了。

## 手动跑

```powershell
cd C:\Users\JF\Desktop\jfclimbing-content-system
.\tools\weekly_sync.ps1                 # 抓取 + 推送
.\tools\weekly_sync.ps1 -SkipScrape     # 只推送
.\tools\weekly_sync.ps1 -SkipPush       # 只抓取
.\tools\weekly_sync.ps1 -Message "…"    # 自定义提交信息
```

抖音登录态过期时：

```powershell
# 1) 扫码登录（浏览器会打开，登录态保存到 .auth-edge\）
& "C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" `
  "tools\dy_review_windows.py" --login-only
# 2) 再跑一次同步
.\tools\weekly_sync.ps1
```

## 改时间 / 启停

```powershell
$T = "JFCS-每周五数据同步到GitHub"

# 改成每周六 20:00
Set-ScheduledTask -TaskName $T -Trigger (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Saturday -At 20:00)

Disable-ScheduledTask -TaskName $T      # 停用
Enable-ScheduledTask  -TaskName $T      # 启用
Start-ScheduledTask   -TaskName $T      # 立刻手动跑一次
Get-ScheduledTaskInfo -TaskName $T      # 看上次运行结果 / 下次运行时间
```

## 已知限制

- **电脑必须开着**。任务设了 `-StartWhenAvailable`，错过的运行会在开机后补跑。
- 任务按「仅在用户登录时运行」配置，因为抓取需要真实浏览器窗口（登录态存在 `jfclimbing-content-system\.auth-edge\`）。
- 抖音登录态几小时到几天会过期，过期的那周需要手动扫码重跑。
- `dy_review_windows.py` 2026-10-11 那次**只抓到 12 条作品**（10-09 的快照有 26 条），旧作品缺失，
  原因未查明 —— 首次自动运行后要核对 `data/douyin/` 里新文件的条目数是否正常。
