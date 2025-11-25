@echo off
echo ========================================
echo Starting Public Access Setup
echo ========================================
echo.

REM Check if ngrok is installed
where ngrok >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] ngrok is not installed or not in PATH
    echo.
    echo Please:
    echo 1. Download ngrok from https://ngrok.com/download
    echo 2. Extract ngrok.exe to this folder or add to PATH
    echo 3. Sign up at https://dashboard.ngrok.com/signup
    echo 4. Get your authtoken and run: ngrok config add-authtoken YOUR_TOKEN
    echo.
    pause
    exit /b 1
)

echo [INFO] Starting ngrok tunnel on port 8000...
echo [INFO] Your backend will be accessible via the ngrok URL shown below
echo [INFO] Press Ctrl+C to stop
echo.
echo ========================================
echo.

REM Start ngrok
ngrok http 8000

pause

