@echo off
echo Starting Service A (gRPC Server)...
:: เริ่ม Service A (gRPC Server) ในหน้าต่างใหม่
start "Service A" python service_a/main.py

:: รอ 3 วินาทีเพื่อให้ Service A เริ่มทำงานเสร็จก่อน
timeout /t 3 /nobreak >nul

echo Starting Service B (FastAPI Client)...
:: เริ่ม Service B (FastAPI) ในหน้าต่างใหม่
start "Service B" python service_b/main.py

echo.
echo Both services are attempting to start in their own windows.
echo Once running, test the API at: http://127.0.0.1:8000/user/1
echo.
pause
