from m_backend.tender_scrapers import TenderScraper
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("Testing eTenders Scraper...")
print("=" * 50)

scraper = TenderScraper()
tenders = scraper.scrape_etenders(max_pages=1)

print(f"\nTotal tenders scraped: {len(tenders)}")
print("\nFirst 3 tenders:")
print("=" * 50)

for i, tender in enumerate(tenders[:3], 1):
    print(f"\n{i}. Tender ID: {tender.get('tender_id')}")
    print(f"   Organization: {tender.get('organization')[:60]}...")
    print(f"   Category: {tender.get('category')[:60]}...")
    print(f"   Value: Rs.{tender.get('value'):,.2f}")
    print(f"   Deadline: {tender.get('deadline')}")
    print(f"   Link: {tender.get('link')}")

print("\n" + "=" * 50)
print("Test complete!")
