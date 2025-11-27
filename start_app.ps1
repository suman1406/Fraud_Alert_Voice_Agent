# Start all services for the Fraud Alert Voice Agent

Write-Host "Starting LiveKit Server..." -ForegroundColor Green
Start-Process -FilePath "livekit-server" -ArgumentList "--dev" -NoNewWindow

Write-Host "Waiting for LiveKit server to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 3

Write-Host "Starting Backend Agent..." -ForegroundColor Green
Start-Process -FilePath "pwsh" -ArgumentList "-Command", "cd backend; uv run python src/agent.py dev" -NoNewWindow

Write-Host "Waiting for backend to initialize..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

Write-Host "Starting Frontend..." -ForegroundColor Green
Start-Process -FilePath "pwsh" -ArgumentList "-Command", "cd frontend; pnpm dev" -NoNewWindow

Write-Host ""
Write-Host "All services started!" -ForegroundColor Cyan
Write-Host "Frontend will be available at: http://localhost:3000" -ForegroundColor Cyan
Write-Host "Press Ctrl+C to stop all services" -ForegroundColor Yellow
Write-Host ""

# Keep the script running
Wait-Process -Name "livekit-server" -ErrorAction SilentlyContinue
