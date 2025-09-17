@echo off
echo Running manual cleanup of simulation containers...
echo.
powershell -ExecutionPolicy Bypass -File "cleanup-sandboxes.ps1"
echo.
pause