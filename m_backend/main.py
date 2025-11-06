import json
import time
import os
import pandas as pd
from datetime import datetime
from fastapi import FastAPI, HTTPException, Request
from selenium import webdriver
from selenium.webdriver.common.by import By
import chromedriver_autoinstaller
from selenium.webdriver.chrome.options import Options
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import threading
from tender_scrapers import TenderScraper

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Web Scraping API is running"}

def save_tenders_data(tenders, source_name="all"):
    """Save tenders data to both JSON and CSV files"""
    if not tenders:
        return {"json_file": None, "csv_file": None}

    # Create data directory if it doesn't exist
    data_dir = os.path.join(os.getcwd(), "scraped_data")
    os.makedirs(data_dir, exist_ok=True)

    # Generate timestamp for unique filenames
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Save to JSON
    json_filename = os.path.join(data_dir, f"tenders_{source_name}_{timestamp}.json")
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(tenders, f, indent=2, ensure_ascii=False)

    # Save to CSV
    csv_filename = os.path.join(data_dir, f"tenders_{source_name}_{timestamp}.csv")
    df = pd.DataFrame(tenders)
    df.to_csv(csv_filename, index=False, encoding='utf-8')

    print(f"Saved {len(tenders)} tenders to:")
    print(f"  JSON: {json_filename}")
    print(f"  CSV: {csv_filename}")

    return {
        "json_file": json_filename,
        "csv_file": csv_filename,
        "count": len(tenders)
    }

@app.get("/scrape-tenders")
async def scrape_tenders(max_per_source: int = 25):
    """Scrape tenders from government websites"""
    try:
        scraper = TenderScraper()
        tenders = scraper.scrape_all_sources(max_per_source)

        # Save data to files
        files_info = save_tenders_data(tenders, "all_sources")

        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_files": files_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/scrape-etenders")
async def scrape_etenders_only(max_results: int = 25):
    """Scrape tenders from eTenders website only"""
    try:
        scraper = TenderScraper()
        tenders = scraper.scrape_etenders(max_results)

        # Save data to files
        files_info = save_tenders_data(tenders, "etenders")

        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_files": files_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/scrape-gem")
async def scrape_gem_only(max_results: int = 25):
    """Scrape tenders from GEM website only"""
    try:
        scraper = TenderScraper()
        tenders = scraper.scrape_gem(max_results)

        # Save data to files
        files_info = save_tenders_data(tenders, "gem")

        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_files": files_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/scrape-cppp")
async def scrape_cppp_only(max_results: int = 25):
    """Scrape tenders from CPPP website only"""
    try:
        scraper = TenderScraper()
        tenders = scraper.scrape_cppp(max_results)

        # Save data to files
        files_info = save_tenders_data(tenders, "cppp")

        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_files": files_info
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)