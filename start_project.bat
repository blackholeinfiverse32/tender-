@echo off
echo Starting Tender Scraper Project...
echo.

echo Starting Backend Server...
start "Backend" cmd /k "cd /d m_backend && python main.py"

echo Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo Starting Frontend...
start "Frontend" cmd /k "streamlit run frontend.py"

echo.
echo Project started successfully!
echo Backend: http://localhost:8002
echo Frontend: http://localhost:8501
echo.
pause