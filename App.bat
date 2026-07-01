@echo off
title CipherVault Pro
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
    echo Python is not installed or not in PATH.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo Setting up virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo Failed to create virtual environment.
        pause
        exit /b 1
    )
)

if exist "requirements.txt" (
    echo Installing dependencies...
    .venv\Scripts\pip install -r requirements.txt
)

echo Starting CipherVault Pro...
.\.venv\Scripts\python.exe main.py
pause
