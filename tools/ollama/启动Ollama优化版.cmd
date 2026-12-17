@echo off
chcp 65001 >nul
rem ============================================================
rem  Ollama 优化启动器（单卡 30HX / Vulkan / 8K 上下文）
rem  用法：双击即可。若提示"已有实例在跑"，先到右下角托盘右键 Ollama → Quit，再双击本文件。
rem ============================================================
setlocal
set "OLLAMA_DIR=%LOCALAPPDATA%\Programs\Ollama"
set "OLLAMA_EXE=%OLLAMA_DIR%\ollama.exe"
set "OLLAMA_APP=%OLLAMA_DIR%\ollama app.exe"

rem --- 只让 Ollama 看见 30HX（Vulkan 设备索引 2），GTX 645 不参与 ---
set "OLLAMA_VULKAN=1"
set "GGML_VK_VISIBLE_DEVICES=2"

rem --- 显存友好配置：8K 上下文 + FlashAttention + q8 缓存 ---
set "OLLAMA_FLASH_ATTENTION=1"
set "OLLAMA_KV_CACHE_TYPE=q8_0"
set "OLLAMA_CONTEXT_LENGTH=8192"
set "OLLAMA_MAX_LOADED_MODELS=1"
set "OLLAMA_NUM_PARALLEL=1"
set "OLLAMA_KEEP_ALIVE=30m"

rem --- 端口检查：已有实例就提示，不重复起 ---
powershell -NoProfile -Command "try { $null = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/version' -TimeoutSec 3; exit 0 } catch { exit 1 }"
if %errorlevel%==0 (
  echo.
  echo   [提示] 已经有一个 Ollama 在运行（11434 被占用）。
  echo   它可能是按旧配置启动的（16K/131K 上下文、吃满显存）。
  echo   请到右下角托盘图标上右键 Ollama -^> Quit，然后重新双击本文件。
  echo.
  pause
  exit /b 0
)

echo   启动 Ollama（优化配置：30HX / Vulkan / 8K / q8 缓存）...
start "" "%OLLAMA_APP%"
timeout /t 6 >nul

powershell -NoProfile -Command "try { $v = Invoke-RestMethod -Uri 'http://127.0.0.1:11434/api/version' -TimeoutSec 10; Write-Host ('  起来了：' + $v.version) } catch { Write-Host '  还没起来，稍等几秒再试'; }"
echo.
echo   常用模型：
echo     jf-agent      Qwen2.5 7B Instruct，会调工具（实测 ~41 tok/s）★ 推荐给 agent 用
echo     r1-8k-gpu     DeepSeek-R1 7B，会推理（实测 ~39 tok/s）
echo     q25-3b-gpu    Qwen2.5 3B，最快（实测 ~75 tok/s）
echo.
echo   用法示例：  ollama run r1-8k-gpu
echo.
pause
