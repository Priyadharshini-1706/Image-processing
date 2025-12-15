@echo off
title Flask Image Access Control System
color 0A
echo ============================================================
echo   Cloud-Based Image Access Control System
echo   Starting Server...
echo ============================================================
echo.

cd /d "%~dp0"

echo Current directory: %CD%
echo.

echo [1/3] Activating virtual environment...
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Creating virtual environment...
    py -m venv venv
    if errorlevel 1 (
        echo ERROR: Failed to create virtual environment!
        pause
        exit /b 1
    )
)
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment!
    echo Trying alternative method...
    venv\Scripts\python.exe -m pip --version >nul 2>&1
    if errorlevel 1 (
        echo ERROR: Python in venv not working!
        pause
        exit /b 1
    )
    set PATH=%~dp0venv\Scripts;%PATH%
)
echo [OK] Virtual environment activated
echo.

echo [2/3] Checking database...
if not exist "image_access.db" (
    echo Database not found. Initializing...
    py init_db.py
    echo.
)
echo [OK] Database ready
echo.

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

py app.py

pause

