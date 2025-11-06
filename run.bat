@echo off
echo Starting Tender Scraper Application...
echo.

echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Starting backend server...
start cmd /k "cd m_backend && python -m uvicorn main:app --host 0.0.0.0 --port 8001"

timeout /t 3 /nobreak > nul

echo Starting frontend...
set STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
streamlit run frontend.py

pause