@echo off
setlocal

:: Get full path of this directory
set "TOOL_DIR=%~dp0"
set "TOOL_BAT=%TOOL_DIR%run.bat"

echo.
echo Registering YouTube To Shorts tool...
echo.

:: Add main key
reg add "HKCR\Directory\Background\shell\YouTubeToShorts" /f >nul
reg add "HKCR\Directory\Background\shell\YouTubeToShorts" /v "MUIVerb" /d "YouTube To Shorts" /f >nul
reg add "HKCR\Directory\Background\shell\YouTubeToShorts" /v "Icon" /d "cmd.exe" /f >nul

:: Add command
reg add "HKCR\Directory\Background\shell\YouTubeToShorts\command" /f >nul
reg add "HKCR\Directory\Background\shell\YouTubeToShorts\command" ^
/ve /d "cmd.exe /k \"\"%TOOL_BAT%\" \"%%V\"\"" /f >nul


echo.
echo Tool successfully registered!
echo.
pause
