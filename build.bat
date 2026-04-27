@echo off
setlocal

set PYTHON=venv\Scripts\python.exe
set PIP=venv\Scripts\pip.exe
set UPX_DIR=%~dp0upx

:: Install PyInstaller if missing
%PYTHON% -c "import PyInstaller" 2>nul || (
    echo Installing PyInstaller...
    %PIP% install pyinstaller
)

echo Generating icon...
%PYTHON% make_icon.py

echo Building yt2s.exe...

%PYTHON% -m PyInstaller ^
    --noconfirm ^
    --onefile ^
    --windowed ^
    --name yt2s ^
    --icon icon.ico ^
    --upx-dir "%UPX_DIR%" ^
    --add-data "venv\Lib\site-packages\customtkinter;customtkinter" ^
    main.py

echo.
if exist dist\yt2s.exe (
    echo Build complete: dist\yt2s.exe
) else (
    echo Build FAILED.
    exit /b 1
)
