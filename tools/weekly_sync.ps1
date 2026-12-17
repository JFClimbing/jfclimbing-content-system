# 每周五自动同步：抓抖音数据 → 推到 GitHub
# 由计划任务 "JFCS-每周五数据同步到GitHub" 调用，也可以手动跑。
#
#   .\tools\weekly_sync.ps1              # 自动模式（登录失效就快速失败）
#   .\tools\weekly_sync.ps1 -SkipScrape  # 只推 GitHub，不抓数据
#   .\tools\weekly_sync.ps1 -Message "..."  # 自定义提交信息

param(
    [switch]$SkipScrape,
    [switch]$SkipPush,
    [string]$Message
)

$Root = Split-Path -Parent $PSScriptRoot
$LogDir = Join-Path $Root "logs"
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$Log = Join-Path $LogDir ("weekly_sync_" + (Get-Date -Format "yyyy-MM-dd") + ".log")

function Write-Log([string]$m) {
    $line = "[" + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + "] " + $m
    Write-Output $line
    Add-Content -Path $Log -Value $line -Encoding UTF8
}

# 优先用 DSH 自带的 Python（已装 playwright）；找不到就退回 PATH 上的 python
$Py = "C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
if (-not (Test-Path $Py)) { $Py = "python" }

# Windows 控制台默认 GBK，Python 打印 emoji 会崩。强制子进程用 UTF-8。
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

Write-Log "=== 每周同步开始（日志：$Log）==="

$scrapeOk = $true
$pushOk = $true
if (-not $SkipScrape) {
    Write-Log "1/2 抓取抖音创作者中心数据…"
    & $Py (Join-Path $Root "tools\dy_review_windows.py") --auto 2>&1 |
        ForEach-Object { $line = $_; Write-Output $line; Add-Content -Path $Log -Value $line -Encoding UTF8 }
    $code = $LASTEXITCODE
    if ($code -ne 0) {
        $scrapeOk = $false
        Write-Log "⚠️ 抓取失败（exit $code）。多半是抖音登录态过期了："
        Write-Log "   → 手动跑一次扫码： & `"$Py`" `"$Root\tools\dy_review_windows.py`" --login-only"
        Write-Log "   → 然后再跑一次本脚本。本次继续推送已有数据。"
    } else {
        Write-Log "✅ 抓取完成"
    }
} else {
    Write-Log "1/2 跳过抓取（-SkipScrape）"
}

if (-not $SkipPush) {
    Write-Log "2/2 推送到 GitHub…"
    $pushArgs = @((Join-Path $Root "tools\push_to_github.py"))
    if ($Message) { $pushArgs += @("--message", $Message) }
    & $Py @pushArgs 2>&1 |
        ForEach-Object { $line = $_; Write-Output $line; Add-Content -Path $Log -Value $line -Encoding UTF8 }
    if ($LASTEXITCODE -ne 0) {
        $pushOk = $false
        Write-Log "❌ 推送失败（exit $LASTEXITCODE）"
    } else {
        Write-Log "✅ 推送完成"
    }
} else {
    Write-Log "2/2 跳过推送（-SkipPush）"
}

if ($scrapeOk -and $pushOk) {
    Write-Log "=== 每周同步结束：全部成功 ==="
    exit 0
} else {
    $why = @()
    if (-not $scrapeOk) { $why += "抓取未完成（登录态可能过期，扫码后重跑）" }
    if (-not $pushOk) { $why += "推送 GitHub 失败" }
    Write-Log ("=== 每周同步结束：未完成 → " + ($why -join " / ") + " ===")
    exit 1
}
