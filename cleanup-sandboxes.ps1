#!/usr/bin/env pwsh
# Cleanup script for simulation containers

Write-Host "Cleaning up simulation containers..." -ForegroundColor Yellow

# Get all containers that match the sim-sim-* pattern
$simContainers = docker ps -a --filter "name=sim-sim-" --format "{{.Names}}"

if ($simContainers) {
    Write-Host "Found simulation containers to clean up:" -ForegroundColor Cyan
    $simContainers | ForEach-Object { Write-Host "  - $_" -ForegroundColor Gray }
    
    # Stop all simulation containers (they will auto-remove due to --rm flag)
    Write-Host "Stopping containers..." -ForegroundColor Blue
    $simContainers | ForEach-Object { 
        docker stop $_ 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  - Stopped and removed $_" -ForegroundColor Green
        } else {
            Write-Host "  ! Failed to stop $_" -ForegroundColor Red
        }
    }
    
    Write-Host "Cleanup completed!" -ForegroundColor Green
} else {
    Write-Host "No simulation containers found to clean up." -ForegroundColor Gray
}

# Also clean up any stopped user_node processes in the main sandbox
Write-Host "Cleaning up any stale user_node processes..." -ForegroundColor Yellow
docker exec sandbox pkill -f user_node.py 2>$null
if ($LASTEXITCODE -eq 0) {
    Write-Host "  - Cleaned up user_node processes" -ForegroundColor Green
} else {
    Write-Host "  - No user_node processes to clean up" -ForegroundColor Gray
}

Write-Host "All done!" -ForegroundColor Magenta
