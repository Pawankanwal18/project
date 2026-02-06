@echo off
REM House Price Prediction - Initial Setup for Windows
REM This script creates the virtual environment and installs dependencies

echo.
echo ======================================================================
echo House Price Prediction - Initial Setup
echo ======================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Detected Python version:
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv .venv

REM Activate virtual environment and install dependencies
echo.
echo Installing dependencies...
call .venv\Scripts\pip.exe install --upgrade pip setuptools
call .venv\Scripts\pip.exe install -r requirements.txt

echo.
echo ======================================================================
echo Setup completed successfully!
echo ======================================================================
echo.
echo Next steps:
echo   1. Run 'train.bat' to train the model
echo   2. Run 'run_app.bat' to start the web application
echo.
pause
