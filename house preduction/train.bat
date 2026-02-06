@echo off
REM House Price Prediction - Training Script for Windows
REM This script trains the machine learning model

echo.
echo ======================================================================
echo House Price Prediction - Model Training
echo ======================================================================
echo.
echo Installing dependencies...
call .venv\Scripts\pip.exe install -q -r requirements.txt

echo.
echo Starting model training...
echo.
call .venv\Scripts\python.exe train_model.py

echo.
echo ======================================================================
echo Training completed!
echo ======================================================================
echo.
pause
