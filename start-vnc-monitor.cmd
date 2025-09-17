@echo off
echo Starting VNC monitor with auto-cleanup...
echo This will monitor VNC connections and clean up simulation containers when VNC is closed.
echo.
powershell -ExecutionPolicy Bypass -File "monitor-vnc-cleanup.ps1" -Verbose
pause