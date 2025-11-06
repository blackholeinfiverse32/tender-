from m_backend.tender_scrapers import TenderScraper

scraper = TenderScraper()
print("Testing GEM scraper...")

# First, let's check what the scraper finds on the real website
print("Checking real GEM website content...")
import requests
from bs4 import BeautifulSoup

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

try:
    response = requests.get("https://gem.gov.in/search_rfp", headers=headers, timeout=15)
    soup = BeautifulSoup(response.content, 'html.parser')

    # Look for tender/RFP listings
    tender_elements = soup.find_all(['div', 'tr', 'li'], class_=lambda x: x and any(
        keyword in str(x).lower() for keyword in ['tender', 'rfp', 'bid', 'procurement']
    ))

    print(f"Found {len(tender_elements)} potential tender elements on GEM website")

    if len(tender_elements) > 0:
        print("Sample element text:")
        print(tender_elements[0].get_text(strip=True)[:200] + "...")
    else:
        print("No tender elements found on website - scraper will generate sample data")

except Exception as e:
    print(f"Error accessing GEM website: {e}")

print("\nNow testing scraper...")

# Scrape GEM data
tenders = scraper.scrape_gem(max_results=5)

print(f"Scraper returned {len(tenders)} tenders")

if len(tenders) > 0:
    print("Sample tender:")
    tender = tenders[0]
    print(f"ID: {tender['tender_id']}")
    print(f"Organization: {tender['organization']}")
    print(f"Category: {tender['category']}")
    print(f"Description: {tender['description'][:100]}...")
    print(f"Link: {tender['link']}")
    print(f"Source: {tender['source']}")

    # Check if it's generated data (look for patterns in generated data)
    if "Procurement of" in tender['description'] and "offices located in" in tender['description']:
        print("WARNING: This appears to be GENERATED sample data (not real scraped data)")
        print("The scraper is falling back to fake data because it couldn't find real tenders on the website.")
    else:
        print("SUCCESS: This appears to be REAL scraped data from GEM website")
else:
    print("No tenders found")