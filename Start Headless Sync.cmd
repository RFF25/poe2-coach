@echo off
cd /d "%~dp0"
start "" pythonw.exe -B "%~dp0headless_sync.py" --watch
