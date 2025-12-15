@echo off
echo ========================================================================
echo   CLOUD-BASED IMAGE ACCESS CONTROL SYSTEM - QUICK START
echo ========================================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

echo [OK] Python found
python --version
echo.

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo [INFO] Creating .env file...
    (
        echo SECRET_KEY=dev-secret-key-change-in-production-12345
        echo DATABASE_URL=sqlite:///image_access.db
        echo AWS_ACCESS_KEY_ID=
        echo AWS_SECRET_ACCESS_KEY=
        echo AWS_REGION=us-east-1
        echo S3_BUCKET_NAME=
        echo MAIL_SERVER=smtp.gmail.com
        echo MAIL_PORT=587
        echo MAIL_USE_TLS=True
        echo MAIL_USERNAME=
        echo MAIL_PASSWORD=
        echo MAIL_DEFAULT_SENDER=
        echo MAX_UPLOAD_SIZE=10485760
        echo ALLOWED_EXTENSIONS=jpg,jpeg,png,gif,webp
    ) > .env
    echo [OK] .env file created
    echo.
)

REM Create virtual environment if it doesn't exist
if not exist "venv\" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [OK] Virtual environment created
    echo.
)

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [OK] Virtual environment activated
echo.

REM Install dependencies
echo [INFO] Checking dependencies...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing dependencies (this may take a few minutes)...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies
        pause
        exit /b 1
    )
    echo [OK] Dependencies installed
    echo.
) else (
    echo [OK] Dependencies already installed
    echo.
)

REM Initialize database if it doesn't exist
if not exist "image_access.db" (
    echo [INFO] Initializing database...
    python init_db.py
    if errorlevel 1 (
        echo [ERROR] Failed to initialize database
        pause
        exit /b 1
    )
    echo [OK] Database initialized
    echo.
)

REM Run the application
echo ========================================================================
echo   STARTING APPLICATION
echo ========================================================================
echo.
echo   Server will start at: http://localhost:5000
echo.
echo   Default Login Credentials:
echo     Email: admin@example.com
echo     Password: admin123
echo.
echo   Press Ctrl+C to stop the server
echo.
echo ========================================================================
echo.

python app.py

