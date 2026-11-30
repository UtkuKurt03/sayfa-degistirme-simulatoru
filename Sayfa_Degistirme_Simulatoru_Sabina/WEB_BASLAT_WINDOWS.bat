@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    py -3 web_app.py
) else (
    python web_app.py
)
if errorlevel 1 (
    echo.
    echo Python 3.10 veya uzeri kurulu olmali.
    pause
)
