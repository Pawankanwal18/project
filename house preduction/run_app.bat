@echo off
REM House Price Prediction - Web Application Launcher for Windows
REM This script starts the Flask web server

echo.
echo ======================================================================
echo House Price Prediction - Web Application
echo ======================================================================
echo.

REM Check if models exist
if not exist "models\model.pkl" (
    echo.
    echo ERROR: Model not found!
    echo.
    echo Please run 'train.bat' first to train the model.
    echo.
    pause
    exit /b 1
)

echo Installing dependencies...
call .venv\Scripts\pip.exe install -q -r requirements.txt

echo.
echo ======================================================================
echo Starting Flask Server...
echo ======================================================================
echo.
echo Opening browser...
echo.
REM Open browser
timeout /t 2 /nobreak >nul
start http://localhost:5000

echo Web server is running at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.

call .venv\Scripts\python.exe app.py
