import json
import os
import time
from datetime import datetime
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from selenium.webdriver.common.by import By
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
    return {"message": "GEM Tender Scraper API is running"}

@app.get("/scrape-gem")
async def scrape_gem(max_pages: int = 10):
    try:
        print(f"API: Starting GEM scrape for {max_pages} pages")
        scraper = TenderScraper()
        tenders = scraper.scrape_gem(max_pages)
        
        data_dir = os.path.join(os.path.dirname(__file__), "scraped_data")
        os.makedirs(data_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_file = os.path.join(data_dir, f"tenders_gem_{timestamp}.json")
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(tenders, f, indent=2, ensure_ascii=False)
        
        print(f"API: Saved {len(tenders)} tenders to {json_file}")
        
        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_file": json_file
        }
    except Exception as e:
        print(f"API Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/get-captcha")
async def get_captcha():
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        import base64
        
        options = Options()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)
        
        driver.get("https://eprocure.gov.in/eprocure/app?page=FrontEndLatestActiveTenders&service=page")
        time.sleep(3)
        
        captcha_img = driver.find_element(By.ID, "captchaImage")
        img_src = captcha_img.get_attribute("src")
        
        driver.quit()
        
        return {"captcha_image": img_src}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/scrape-etenders-with-captcha")
async def scrape_etenders_with_captcha(request: Request):
    try:
        body = await request.json()
        captcha_text = body.get("captcha")
        max_pages = body.get("max_pages", 10)
        
        print(f"API: Starting eTenders scrape with CAPTCHA: {captcha_text}")
        scraper = TenderScraper()
        tenders = scraper.scrape_etenders_with_captcha(max_pages, captcha_text)
        
        data_dir = os.path.join(os.path.dirname(__file__), "scraped_data")
        os.makedirs(data_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_file = os.path.join(data_dir, f"tenders_etenders_{timestamp}.json")
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(tenders, f, indent=2, ensure_ascii=False)
        
        print(f"API: Saved {len(tenders)} tenders to {json_file}")
        
        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_file": json_file
        }
    except Exception as e:
        print(f"API Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/scrape-etenders")
async def scrape_etenders(max_pages: int = 10):
    try:
        print(f"API: Starting eTenders scrape for {max_pages} pages")
        scraper = TenderScraper()
        tenders = scraper.scrape_etenders(max_pages)
        
        data_dir = os.path.join(os.path.dirname(__file__), "scraped_data")
        os.makedirs(data_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_file = os.path.join(data_dir, f"tenders_etenders_{timestamp}.json")
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(tenders, f, indent=2, ensure_ascii=False)
        
        print(f"API: Saved {len(tenders)} tenders to {json_file}")
        
        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_file": json_file
        }
    except Exception as e:
        print(f"API Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/scrape-all")
async def scrape_all(max_pages: int = 10):
    try:
        print(f"API: Starting scrape from all sources for {max_pages} pages each")
        scraper = TenderScraper()
        tenders = scraper.scrape_all_sources(max_pages)
        
        data_dir = os.path.join(os.path.dirname(__file__), "scraped_data")
        os.makedirs(data_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        json_file = os.path.join(data_dir, f"tenders_all_{timestamp}.json")
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(tenders, f, indent=2, ensure_ascii=False)
        
        print(f"API: Saved {len(tenders)} tenders to {json_file}")
        
        return {
            "status": "success",
            "count": len(tenders),
            "tenders": tenders,
            "saved_file": json_file
        }
    except Exception as e:
        print(f"API Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
