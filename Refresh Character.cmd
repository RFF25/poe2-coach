@echo off
cd /d "%~dp0"
python.exe -B "%~dp0headless_sync.py"
pause
