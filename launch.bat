@echo off
REM =============================================
REM  Program Launcher for Windows
REM  Drawer FastAPI Server
REM  Author: wel2018
REM  Update: 2026-02-07
REM =============================================

REM ---- USER CONFIG ----
set "APP_DIR=D:\drawer"
set "LAUNCH_SCRIPT=drawer_fastapi_server.py"
REM  path: C:\ProgramData\Microsoft\Windows\Start Menu\Programs\StartUp
REM ----------------------

echo [%date% %time%] Starting program...

REM ---- change to app dir ----
cd /d "%APP_DIR%"
if errorlevel 1 (
    echo [%date% %time%] ERROR: cannot change directory %APP_DIR% 
    exit /b 1
)

:run_main
echo [%date% %time%] Launching %LAUNCH_SCRIPT% ...

REM source /home/XXX/miniconda3/bin/activate $ENV_NAME
REM %APP_DIR%\.venv\Scripts\python.exe "%LAUNCH_SCRIPT%"
REM call "%USERPROFILE%\miniconda3\Scripts\activate.bat" "%USERPROFILE%\miniconda3"
set PYTHON_EXE=%USERPROFILE%\miniconda3\envs\drawer\python.exe
%PYTHON_EXE% "%LAUNCH_SCRIPT%"
echo [%date% %time%] Program exited.
pause
