@echo off
title TransfoMind - Transformer NLP Project
cd /d "%~dp0"
echo ==========================================
echo       TransfoMind NLP Project
echo ==========================================
echo.
where python >nul 2>nul
if errorlevel 1 (
  echo Python was not found. Install Python 3.10 or 3.11 and enable Add Python to PATH.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo [1/3] Creating virtual environment...
  python -m venv .venv
)
echo [2/3] Installing required packages...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error
echo.
echo [3/3] Starting backend and frontend...
echo Open http://127.0.0.1:8000 in your browser.
echo First startup downloads the pretrained Transformer model.
echo Keep this window open while using the project.
".venv\Scripts\python.exe" -m uvicorn app:app --host 127.0.0.1 --port 8000
goto end
:error
echo.
echo Setup failed. Check your internet connection and Python installation.
pause
:end
