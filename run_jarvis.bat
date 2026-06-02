@echo off
title Collin Assistant
cd /d "%~dp0"
C:\Python313\python.exe Jarvis\jarvis.py
if errorlevel 1 (
    echo.
    echo Collin exited with error code %errorlevel%
    pause
)
