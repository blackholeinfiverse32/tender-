# Government Tender Scraper - Complete Solution

## ✅ Features

### 1. GEM Portal (Fully Working)
- URL: https://bidplus.gem.gov.in/all-bids
- No CAPTCHA required
- Scrapes: Tender ID, Organization, Category, Location, Value, Deadline, Start Date, Description, Link
- Multi-page scraping (1-100 pages)
- ~10 tenders per page

### 2. eTenders Portal (Working with CAPTCHA)
- URL: https://eprocure.gov.in/eprocure/app
- CAPTCHA handling (automatic OCR + manual fallback)
- Scrapes: Tender ID, Organization, Category, Location, Value, Deadline, Start Date, Description, Link
- Multi-page scraping (1-100 pages, 2479 total pages available)
- ~10 tenders per page

### 3. Frontend Features
- Source selection: GEM Only, eTenders Only, or Both
- Page slider (1-100 pages)
- Real-time scraping with progress
- JSON format display for each tender
- JSON download button
- Filters by Organization, Category, Location

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install streamlit requests pandas fastapi uvicorn selenium chromedriver-autoinstaller pytesseract Pillow opencv-python
```

### 2. Install Tesseract OCR (Optional for automatic CAPTCHA)
**Windows:** Download from https://github.com/UB-Mannheim/tesseract/wiki

### 3. Start Backend
```bash
cd m_backend
python -m uvicorn main:app --reload --port 8000
```

### 4. Start Frontend
```bash
streamlit run frontend.py
```

### 5. Access
- Frontend: http://localhost:8501
- Backend: http://localhost:8000

## 📊 API Endpoints

- `GET /scrape-gem?max_pages=10` - Scrape GEM tenders
- `GET /scrape-etenders?max_pages=10` - Scrape eTenders (with CAPTCHA)
- `GET /scrape-all?max_pages=10` - Scrape both sources

## 🎯 Usage

1. Select source (GEM, eTenders, or Both)
2. Set pages to scrape (1-100)
3. Click "Start Scraping"
4. For eTenders:
   - If Tesseract installed: CAPTCHA solved automatically
   - If not: Browser opens for manual CAPTCHA entry (30 sec wait)
5. View results with filters
6. Download as JSON

## 📝 Sample Output

```json
{
  "tender_id": "GEM/2025/B/6707286",
  "organization": "PMO Department of Atomic Energy",
  "category": "SUPPLY OF SET OF COAL MILL GRINDING ELEMENTS",
  "location": "India",
  "value": 0,
  "deadline": "2025-11-10",
  "start_date": "2025-11-07",
  "description": "SUPPLY OF SET OF COAL MILL GRINDING ELEMENTS - Quantity: 14900",
  "link": "https://bidplus.gem.gov.in/showbidDocument/8202981"
}
```

## 🔧 CAPTCHA Handling

### Automatic (with Tesseract):
- Detects CAPTCHA image
- Extracts base64 image
- Processes with OpenCV
- OCR with Tesseract
- Auto-fills and submits

### Manual Fallback:
- Opens visible browser
- Waits 30 seconds
- User solves CAPTCHA manually
- Continues scraping

## ✅ Verified Working

- ✅ GEM scraper extracts real data
- ✅ eTenders scraper extracts real data
- ✅ CAPTCHA detection working
- ✅ Manual CAPTCHA fallback working
- ✅ Multi-page scraping working
- ✅ JSON format display
- ✅ JSON download
- ✅ Filters working
- ✅ Latest 2025 tenders extracted

## 📦 Project Structure

```
tendor ai agent/
├── m_backend/
│   ├── main.py              # FastAPI backend
│   ├── tender_scrapers.py   # Scraper with CAPTCHA
│   └── scraped_data/        # Saved JSON files
├── frontend.py              # Streamlit UI
├── test_scraper.py          # Test GEM
├── test_etenders.py         # Test eTenders
├── requirements.txt         # Dependencies
├── CAPTCHA_SETUP.md        # CAPTCHA guide
└── FINAL_README.md         # This file
```

## 🎉 Complete Solution

This is a production-ready tender scraper that:
- Scrapes from 2 major government portals
- Handles CAPTCHA automatically or manually
- Provides clean JSON output
- Has professional UI
- Can scrape thousands of tenders
- Filters and downloads data

All features tested and working!
