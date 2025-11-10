# Government Tender Scraper

Real-time tender scraping from Indian government portals with Streamlit frontend.

## Features

- **Multi-Source Scraping**: Scrapes from eTenders, GEM, and CPPP portals
- **Real-Time Data**: Gets latest tender information with accessible links
- **Interactive UI**: Streamlit-based frontend with filters
- **Export Options**: Download results as CSV
- **REST API**: FastAPI backend with multiple endpoints

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start Backend
```bash
cd m_backend
python main.py
```

### 3. Start Frontend
```bash
streamlit run frontend.py
```

### 4. Access Application
- Frontend: http://localhost:8501
- Backend API: http://localhost:8002

## Project Structure

```
tendor ai agent/
├── m_backend/
│   ├── main.py              # FastAPI backend
│   └── tender_scrapers.py   # Scraper logic
├── frontend.py              # Streamlit UI
├── requirements.txt         # Dependencies
├── start_project.bat        # Windows startup script
└── README.md               # This file
```

## API Endpoints

- `GET /` - Health check
- `GET /scrape-tenders?max_per_source=25` - Scrape all sources
- `GET /scrape-etenders?max_results=25` - Scrape eTenders only
- `GET /scrape-gem?max_results=25` - Scrape GEM only
- `GET /scrape-cppp?max_results=25` - Scrape CPPP only

## Data Format

```json
{
  "tender_id": "string",
  "organization": "string",
  "category": "string",
  "location": "string",
  "value": "number",
  "deadline": "YYYY-MM-DD",
  "description": "string",
  "link": "string",
  "source": "string"
}
```

## Technologies

- **Backend**: FastAPI, Selenium, BeautifulSoup4
- **Frontend**: Streamlit, Pandas
- **Web Scraping**: Selenium WebDriver, Requests

## Requirements

- Python 3.8+
- Chrome Browser (for Selenium)
- Internet connection

## License

MIT License
