@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

netstat -ano | findstr ":8787" | findstr "LISTENING" >nul
if not errorlevel 1 (
  echo 服务已经在运行，直接打开浏览器。
  start "" http://127.0.0.1:8787
  exit /b 0
)

if not exist ".venv\Scripts\python.exe" (
  echo [1/3] 创建虚拟环境...
  python -m venv .venv
  if errorlevel 1 (
    echo 创建失败：请先安装 Python 3.10+ 并加入 PATH。
    pause
    exit /b 1
  )
)

echo [2/3] 检查依赖...
".venv\Scripts\python.exe" -m pip install -r requirements.txt -q

echo [3/3] 启动 PromptRange: http://127.0.0.1:8787
start "" /min powershell -NoProfile -WindowStyle Hidden -Command "Start-Sleep -Seconds 2; Start-Process 'http://127.0.0.1:8787'"
".venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8787
pause
