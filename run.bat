@echo off
echo ========================================
echo   GEM Tender Scraper - Starting...
echo ========================================
echo.

echo [1/2] Starting Backend Server...
start "Backend Server" cmd /k "cd m_backend && python -m uvicorn main:app --reload --port 8000"

echo Waiting for backend to start...
timeout /t 5 /nobreak > nul

echo.
echo [2/2] Starting Frontend...
streamlit run frontend.py

pause
