#!/usr/bin/env pwsh
# VNC Connection Monitor and Auto-Cleanup Script

param(
    [int]$CheckIntervalSeconds = 30,
    [switch]$Verbose
)

Write-Host "Starting VNC connection monitor..." -ForegroundColor Green
Write-Host "Will check for VNC connections every $CheckIntervalSeconds seconds" -ForegroundColor Gray
Write-Host "Press Ctrl+C to stop monitoring" -ForegroundColor Gray
Write-Host ""

$lastConnectionCount = -1

try {
    while ($true) {
        # Check VNC connections by looking at noVNC websocket connections
        $vncConnections = docker exec sandbox netstat -tn 2>$null | Select-String ":5901.*ESTABLISHED" | Measure-Object | Select-Object -ExpandProperty Count
        
        if ($Verbose -and $vncConnections -ne $lastConnectionCount) {
            Write-Host "$(Get-Date -Format 'HH:mm:ss') - Active VNC connections: $vncConnections" -ForegroundColor Cyan
        }
        
        # If no VNC connections and we had connections before, trigger cleanup
        if ($vncConnections -eq 0 -and $lastConnectionCount -gt 0) {
            Write-Host "" 
            Write-Host "VNC connection closed - triggering cleanup..." -ForegroundColor Yellow
            
            # Run the cleanup script
            & ".\cleanup-sandboxes.ps1"
            
            Write-Host ""
            Write-Host "Continuing to monitor VNC connections..." -ForegroundColor Green
        }
        
        $lastConnectionCount = $vncConnections
        
        Start-Sleep -Seconds $CheckIntervalSeconds
    }
} catch {
    if ($_.Exception.Message -notmatch "terminated by the user") {
        Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
    }
} finally {
    Write-Host ""
    Write-Host "VNC monitor stopped." -ForegroundColor Gray
}