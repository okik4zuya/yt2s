@echo off
echo.
echo Removing YouTube To AI Shorts tool...
echo.

reg delete "HKCR\Directory\Background\shell\YouTubeToShorts" /f >nul

echo.
echo ✅ Tool successfully removed!
echo.
pause
