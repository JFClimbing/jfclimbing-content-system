@echo off
chcp 65001 >nul
rem ============================================================
rem  本地 AI 操作台 —— 启动服务并打开页面
rem  用本地 Ollama（jf-agent / Qwen2.5-7B）+ 30HX 显卡
rem ============================================================
setlocal
set "PY=C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
set "HERE=%~dp0"
cd /d "%HERE%"

echo.
echo   正在启动本地 AI 操作台...
echo   页面地址： http://127.0.0.1:8899
echo.

start "" http://127.0.0.1:8899
"%PY%" "%HERE%server.py"

echo.
echo   服务已退出。按任意键关闭窗口。
pause >nul
