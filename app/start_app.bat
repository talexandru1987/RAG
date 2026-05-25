@echo off
setlocal
cd /d "%~dp0"
set "PYTHON_EXE=%~dp0portable_python\python.exe"
if not exist "%PYTHON_EXE%" set "PYTHON_EXE=python"
"%PYTHON_EXE%" start_app.py
pause
