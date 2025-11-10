@echo off
title GEM Tender Scraper
color 0A

echo.
echo ========================================
echo    GEM TENDER SCRAPER
echo ========================================
echo.
echo Starting application...
echo.

echo [Step 1/2] Starting Backend Server...
start "Backend API" cmd /k "cd m_backend && python -m uvicorn main:app --reload --port 8000"

echo Waiting 5 seconds for backend to initialize...
timeout /t 5 /nobreak > nul

echo.
echo [Step 2/2] Starting Frontend...
echo.
echo Frontend will open in your browser at http://localhost:8501
echo Backend API running at http://localhost:8000
echo.

streamlit run frontend.py

pause
