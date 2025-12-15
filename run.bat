@echo off
chcp 65001 >nul
title Flask Image Access Control System
color 0A
cls

echo ============================================================
echo   Cloud-Based Image Access Control System
echo   Starting Server...
echo ============================================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Display current directory
echo Current directory: %CD%
echo.

REM Check if app.py exists
if not exist "app.py" (
    echo ERROR: app.py not found in current directory!
    echo.
    echo Please make sure you're running this from the project folder:
    echo d:\Image processing
    echo.
    pause
    exit /b 1
)
echo [OK] app.py found
echo.

REM Check Python
echo [1/3] Checking Python...
py --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('py --version') do set PYTHON_VERSION=%%i
echo [OK] %PYTHON_VERSION%
echo.

REM Check database
echo [2/3] Checking database...
if not exist "image_access.db" (
    echo Database not found. Initializing...
    py init_db.py
    if errorlevel 1 (
        echo ERROR: Failed to initialize database!
        pause
        exit /b 1
    )
    echo.
)
echo [OK] Database ready
echo.

REM Start server
echo [3/3] Starting Flask server...
echo.
echo ============================================================
echo   Server will be available at:
echo   http://localhost:5000
echo.
echo   Login Credentials:
echo   Email: admin@example.com
echo   Password: admin123
echo.
echo   Press Ctrl+C to stop the server
echo ============================================================
echo.

REM Run the app
py app.py

if errorlevel 1 (
    echo.
    echo ERROR: Server failed to start!
    echo.
    echo Common issues:
    echo 1. Make sure you're in the correct folder: d:\Image processing
    echo 2. Check if Python is installed: py --version
    echo 3. Check error messages above
    echo.
    pause
)
