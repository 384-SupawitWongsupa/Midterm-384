$serviceA = Start-Process python -ArgumentList "service_a/main.py" -PassThru -NoNewWindow
Write-Host "Service A (gRPC Server) started with PID $($serviceA.Id)"

Start-Sleep -Seconds 2

$serviceB = Start-Process python -ArgumentList "service_b/main.py" -PassThru -NoNewWindow
Write-Host "Service B (FastAPI + gRPC Client) started with PID $($serviceB.Id)"

Write-Host "Both services are running."
Write-Host "Test the API at: http://127.0.0.1:8000/user/1"
Write-Host "Press any key to stop both services..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

Stop-Process -Id $serviceA.Id -Force
Stop-Process -Id $serviceB.Id -Force
Write-Host "Services stopped."
