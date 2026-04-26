@echo off
REM Book Recommender - Development Setup (Windows)

color 0A
title Book Recommender - Development Setup

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   Book Recommender - Development Setup
echo ========================================
echo.

REM Get the directory where this batch file is located
set "SCRIPT_DIR=%~dp0"

REM ===== START BACKEND =====
echo [INFO] Starting Backend...

cd /d "%SCRIPT_DIR%backend"

REM Check if venv exists
if not exist "venv" (
    echo [WARNING] Virtual environment not found. Creating venv...
    python -m venv venv
)

REM Activate venv and start the backend
call venv\Scripts\activate.bat
echo [OK] Virtual environment activated
echo [OK] Backend starting on http://127.0.0.1:5000
start "Flask Backend" python app.py
timeout /t 2 /nobreak

REM ===== START FRONTEND =====
echo [INFO] Starting Frontend...

cd /d "%SCRIPT_DIR%frontend"

echo [OK] Frontend starting on http://localhost:5173
start "React Frontend" cmd /k npm run dev

echo.
echo ========================================
echo [OK] All services are running!
echo ========================================
echo Backend:  http://127.0.0.1:5000
echo Frontend: http://localhost:5173
echo ========================================
echo.
echo Close any terminal window to stop services.
echo.

pause
