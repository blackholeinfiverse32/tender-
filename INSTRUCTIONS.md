# GEM Tender Scraper - Instructions

## 🚀 How to Run

### Step 1: Start Backend Server
Open **Terminal 1** and run:
```bash
cd m_backend
python -m uvicorn main:app --reload --port 8000
```

### Step 2: Start Frontend
Open **Terminal 2** and run:
```bash
streamlit run frontend.py
```

### Step 3: Access Application
- Frontend will open automatically at: **http://localhost:8501**
- Backend API available at: **http://localhost:8000**

## 📋 Features

✅ **Real-time scraping** from GEM bidplus portal
✅ **Multi-page scraping** (1-100 pages, ~10 tenders per page)
✅ **JSON format display** for each tender
✅ **Download as JSON** file
✅ **Filter by** Organization, Category, Location
✅ **All tender fields** displayed:
   - tender_id
   - organization
   - category
   - location
   - value
   - deadline
   - start_date
   - description
   - link

## 🎯 Usage

1. Set number of pages to scrape (1-100)
2. Click "🚀 Start Scraping"
3. Wait for scraping to complete
4. View results with filters
5. Expand any tender to see JSON format
6. Download all data as JSON file

## ✅ Verified Working

- Scraper extracts real data from GEM portal
- All fields populated correctly
- JSON format displayed in UI
- JSON download works
- Latest 2025 tenders extracted
