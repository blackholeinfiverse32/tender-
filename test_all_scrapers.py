from m_backend.tender_scrapers import TenderScraper

def test_scraper_realtime(scraper_method, source_name, max_results=5):
    """Test if scraper returns real-time data or generated data"""
    scraper = TenderScraper()
    print(f"\n=== Testing {source_name} Scraper ===")

    try:
        tenders = scraper_method(max_results)
        print(f"Returned {len(tenders)} tenders")

        if len(tenders) == 0:
            print(f"[FAIL] {source_name}: No data returned")
            return False

        # Check first tender for signs of generated data
        tender = tenders[0]
        description = tender.get('description', '')

        # Patterns that indicate generated data
        generated_patterns = {
            'eTenders': ['Detailed specifications available in tender document'],
            'GEM': ['Procurement of', 'offices located in', 'Quality specifications as per government standards'],
            'CPPP': ['Comprehensive project with detailed technical requirements']
        }

        is_generated = any(pattern in description for pattern in generated_patterns.get(source_name, []))

        if is_generated:
            print(f"[FAIL] {source_name}: Returning GENERATED sample data (not real-time)")
            print(f"Sample description: {description[:100]}...")
            return False
        else:
            print(f"[PASS] {source_name}: Appears to be REAL-TIME scraped data")
            print(f"Sample description: {description[:100]}...")
            return True

    except Exception as e:
        print(f"[ERROR] {source_name}: Error - {str(e)}")
        return False

# Test all three scrapers
scraper = TenderScraper()

results = {
    'eTenders': test_scraper_realtime(scraper.scrape_etenders, 'eTenders'),
    'GEM': test_scraper_realtime(scraper.scrape_gem, 'GEM'),
    'CPPP': test_scraper_realtime(scraper.scrape_cppp, 'CPPP')
}

print("\n" + "="*50)
print("SUMMARY:")
print("="*50)

all_realtime = True
for source, is_realtime in results.items():
    status = "[PASS] REAL-TIME" if is_realtime else "[FAIL] GENERATED"
    print(f"{source}: {status}")
    if not is_realtime:
        all_realtime = False

if all_realtime:
    print("\nSUCCESS: ALL SCRAPERS ARE WORKING IN REAL-TIME!")
else:
    print("\nWARNING: SOME SCRAPERS ARE FALLING BACK TO GENERATED DATA")
    print("The scrapers need to be updated to properly extract real-time data from the websites.")