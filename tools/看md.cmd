@echo off
chcp 65001 >nul
setlocal
set PY=C:\Users\JF\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe
set MD2PDF=D:\骄峰运营\tools\md2pdf.py
set EDGE=C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe

if "%~1"=="" (
  echo 用法：把 .md 文件拖到这个图标上，松开即可用浏览器打开。
  echo.
  echo 或者双击本文件，会把「野攀拍摄_可发微信」里最新的 md 打开。
  goto :findlatest
)

:loop
if "%~1"=="" goto :done
set "F=%~1"
set "NAME=%~n1"
set "OUT=%TEMP%\mdview_%RANDOM%.html"
if not exist "%F%" (
  echo [跳过] 找不到文件：%F%
  shift
  goto :loop
)
echo 正在打开：%F%
"%PY%" "%MD2PDF%" "%F%" "%OUT%" "%NAME%" >nul 2>&1
if exist "%OUT%" (
  start "" "%EDGE%" "%OUT%"
) else (
  echo [失败] 转换失败，可能文件不是 UTF-8 的 md。
)
shift
goto :loop

:findlatest
for /f "delims=" %%i in ('dir /b /o-d "D:\骄峰运营\ops-manual\*.md" 2^>nul') do (
  set "LATEST=D:\骄峰运营\ops-manual\%%i"
  goto :openlatest
)
echo 没找到 md 文件。
pause
exit /b

:openlatest
"%PY%" "%MD2PDF%" "%LATEST%" "%TEMP%\mdview_latest.html" "最新文档" >nul 2>&1
start "" "%EDGE%" "%TEMP%\mdview_latest.html"
echo 已打开：%LATEST%
timeout /t 2 >nul
exit /b

:done
timeout /t 1 >nul
exit /b
