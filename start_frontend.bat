@echo off
echo Starting DFSS Frontend...
echo.
echo Make sure the following services are running:
echo - Metadata Server: http://localhost:5000
echo - Storage Nodes: http://localhost:5001,5002,5003
echo.
echo Starting frontend on http://localhost:8000
echo.

cd /d %~dp0
python src\frontend\app.py

pause