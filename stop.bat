@echo off
chcp 65001 >nul
setlocal
set FOUND=0

for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":8787" ^| findstr "LISTENING"') do (
  echo 停止 PromptRange 进程 %%a ...
  taskkill /PID %%a /F >nul 2>&1
  set FOUND=1
)

if "%FOUND%"=="0" (
  echo 没有发现运行中的 PromptRange 服务（端口 8787）。
) else (
  echo 已停止。
)
pause
