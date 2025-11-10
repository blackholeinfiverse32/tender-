from m_backend.tender_scrapers import TenderScraper
import json

print("Testing GEM Scraper...")
print("=" * 50)

scraper = TenderScraper()
tenders = scraper.scrape_gem(max_pages=2)

print(f"\nTotal tenders scraped: {len(tenders)}")
print("\nFirst 3 tenders:")
print("=" * 50)

for i, tender in enumerate(tenders[:3], 1):
    print(f"\n{i}. Tender ID: {tender.get('tender_id')}")
    print(f"   Organization: {tender.get('organization')[:60]}...")
    print(f"   Category: {tender.get('category')[:60]}...")
    print(f"   Deadline: {tender.get('deadline')}")
    print(f"   Link: {tender.get('link')}")

print("\n" + "=" * 50)
print("Test complete!")
