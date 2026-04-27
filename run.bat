@echo off
setlocal

:: ============================================
:: BASE PATH (where tool is installed)
:: ============================================
set "TOOL_DIR=%~dp0"

:: ============================================
:: TARGET FOLDER (passed from context menu)
:: ============================================
set "WORK_DIR=%~1"

:: Debug (optional)
:: echo TOOL_DIR = %TOOL_DIR%
:: echo WORK_DIR = %WORK_DIR%

if "%WORK_DIR%"=="" (
    echo No workspace received.
    pause
    exit /b
)

:: ============================================
:: PYTHON FROM TOOL VENV
:: ============================================
set "PYTHON=%TOOL_DIR%..\venv\Scripts\python.exe"

:: ============================================
:: RUN MAIN SCRIPT
:: ============================================
"%PYTHON%" "%TOOL_DIR%main.py" "%WORK_DIR%"

pause
