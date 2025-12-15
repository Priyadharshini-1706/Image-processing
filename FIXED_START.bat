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

cd /d "%~dp0"
echo Current directory: %CD%
echo.

REM Check app.py exists
if not exist "app.py" (
    echo [ERROR] app.py not found!
    echo Please make sure you're in: d:\Image processing
    pause
    exit /b 1
)

REM Check Python
echo [1/4] Checking Python...
py --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    pause
    exit /b 1
)
for /f "tokens=*" %%i in ('py --version') do echo [OK] %%i
echo.

REM Check Flask
echo [2/4] Checking Flask...
py -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Flask not found. Installing packages...
    echo This may take a few minutes...
    py -m pip install Flask Flask-SQLAlchemy Flask-Login Flask-WTF WTForms Werkzeug python-dotenv flask-mail boto3 "SQLAlchemy<2.0" "Flask-SQLAlchemy<3.0" "Flask<3.0" jinja2 markupsafe blinker itsdangerous click colorama typing-extensions --quiet
    if errorlevel 1 (
        echo [ERROR] Failed to install packages!
        pause
        exit /b 1
    )
    echo [OK] Packages installed
) else (
    echo [OK] Flask is installed
)
echo.

REM Check database
echo [3/4] Checking database...
if not exist "image_access.db" (
    echo Database not found. Initializing...
    py init_db.py
    if errorlevel 1 (
        echo [ERROR] Failed to initialize database!
        pause
        exit /b 1
    )
)
echo [OK] Database ready
echo.

REM Start server
echo [4/4] Starting Flask server...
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
    echo [ERROR] Server failed to start!
    echo Check error messages above.
    pause
)

