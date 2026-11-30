@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  py -3 main.py -f data/ornek.txt -k 3 --summary --no-color
) else (
  python main.py -f data/ornek.txt -k 3 --summary --no-color
)
pause
