@echo off
chcp 65001 >nul
title 选区录屏
set PY=C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe
set PYTHONIOENCODING=utf-8
"%PY%" "%~dp0recorder.py"
echo.
pause
