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

echo [1/3] Checking Python...
py --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found!
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)
py --version
echo [OK] Python found
echo.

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

if errorlevel 1 (
    echo.
    echo ERROR: Server failed to start!
    echo Check the error messages above.
    pause
)

