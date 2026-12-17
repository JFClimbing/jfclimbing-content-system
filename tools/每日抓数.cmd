@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
set PYTHONPATH=C:\Users\JF\.dsh\pylibs
cd /d D:\骄峰运营
"C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" tools\dy_review_windows.py --headless >> ops-manual\logs\每日抓数_抖音.log 2>&1
"C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" tools\xhs_login.py --headless --timeout 40 >> ops-manual\logs\每日抓数_小红书.log 2>&1
echo [%date% %time%] done >> ops-manual\logs\每日抓数_状态.log
