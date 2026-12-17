@echo off
chcp 65001 >nul
rem ============================================================
rem  一键测速：给指定模型跑 120 个 token，打印 tok/s
rem  用法：  测速.cmd             （默认测 r1-8k-gpu）
rem          测速.cmd q25-3b-gpu
rem ============================================================
setlocal
set "MODEL=%~1"
if "%MODEL%"=="" set "MODEL=r1-8k-gpu"

powershell -NoProfile -Command ^
  "$body = '{\"model\":\"%MODEL%\",\"prompt\":\"Write one short sentence about training your fingers for climbing.\",\"stream\":false,\"options\":{\"num_predict\":120}}';" ^
  "$Bytes = [System.Text.Encoding]::UTF8.GetBytes($body);" ^
  "try { $r = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/generate' -Method Post -Body $Bytes -ContentType 'application/json' -TimeoutSec 300 }" ^
  "catch { Write-Host ''; Write-Host '  调用失败：Ollama 没起来，或 11434 没在听。先双击 启动Ollama优化版.cmd'; exit 1 };" ^
  "$eval = $r.eval_count / ($r.eval_duration/1e9);" ^
  "$pr = $r.prompt_eval_count / ($r.prompt_eval_duration/1e9);" ^
  "Write-Host '';" ^
  "Write-Host ('  模型: ' + $r.model);" ^
  "Write-Host ('  生成速度: ' + [math]::Round($eval,1) + ' tok/s');" ^
  "Write-Host ('  读提示速度: ' + [math]::Round($pr,1) + ' tok/s');" ^
  "Write-Host ('  加载耗时: ' + [math]::Round($r.load_duration/1e9,1) + ' s');"
echo.
pause
