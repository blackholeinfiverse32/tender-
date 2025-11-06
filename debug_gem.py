import requests
from bs4 import BeautifulSoup

print("Debugging GEM bidplus portal...")

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
}

try:
    response = requests.get("https://bidplus.gem.gov.in/all-bids", headers=headers, timeout=15)
    print(f"Response status: {response.status_code}")
    print(f"Response content length: {len(response.content)}")

    soup = BeautifulSoup(response.content, 'html.parser')

    # Check for tender cards
    tender_cards = soup.find_all('div', class_='card')
    print(f"Found {len(tender_cards)} tender cards")

    if len(tender_cards) > 0:
        print("\nFirst card HTML:")
        print(tender_cards[0].prettify()[:1000])

        # Check specific elements
        bid_no_elem = tender_cards[0].find('p', class_='bid_no')
        print(f"\nBid number element: {bid_no_elem}")

        if bid_no_elem:
            bid_link = bid_no_elem.find('a', class_='bid_no_hover')
            print(f"Bid link: {bid_link}")
            if bid_link:
                print(f"Bid text: {bid_link.get_text(strip=True)}")

        dept_elem = tender_cards[0].find('strong', string='Department Name And Address:')
        print(f"Department element: {dept_elem}")

        items_elem = tender_cards[0].find('strong', string='Items:')
        print(f"Items element: {items_elem}")

        end_date_elem = tender_cards[0].find('span', class_='end_date')
        print(f"End date element: {end_date_elem}")

    else:
        print("No tender cards found. Looking for other elements...")

        # Look for table rows that might contain tender data
        table_rows = soup.find_all('tr')
        print(f"Found {len(table_rows)} table rows")

        if len(table_rows) > 5:  # Skip header rows
            print("First few table rows:")
            for i, row in enumerate(table_rows[1:4]):  # Skip first row (header)
                print(f"Row {i+1}: {row.get_text(strip=True)[:200]}...")

        # Look for any div with 'bid' in class
        bid_elements = soup.find_all(['div', 'tr'], class_=lambda x: x and 'bid' in str(x).lower())
        print(f"Found {len(bid_elements)} elements with 'bid' in class")

        if len(bid_elements) > 0:
            print("First bid element:")
            print(bid_elements[0].prettify()[:500])

        # Check for specific patterns from the HTML you provided
        print("\nLooking for specific patterns...")

        # Look for any links with bid numbers
        all_links = soup.find_all('a', href=lambda x: x and 'showbidDocument' in str(x))
        print(f"Found {len(all_links)} links with showbidDocument")

        if len(all_links) > 0:
            print("First showbidDocument link:")
            print(all_links[0])
            print(f"Text: {all_links[0].get_text(strip=True)}")
            print(f"Href: {all_links[0].get('href')}")

        # Look for bid_no_hover class specifically
        bid_no_links = soup.find_all('a', class_='bid_no_hover')
        print(f"Found {len(bid_no_links)} bid_no_hover links")

        if len(bid_no_links) > 0:
            print("First bid link:")
            print(bid_no_links[0])
            print(f"Text: {bid_no_links[0].get_text(strip=True)}")
            print(f"Href: {bid_no_links[0].get('href')}")

        # Look for department info
        dept_strong = soup.find('strong', string='Department Name And Address:')
        if dept_strong:
            print("Found department section!")
            dept_div = dept_strong.find_next('div', class_='row')
            if dept_div:
                print(f"Department text: {dept_div.get_text(strip=True)}")

        # Check if the page is loaded with JavaScript (might need Selenium)
        script_tags = soup.find_all('script')
        has_js_content = any('bid' in str(script).lower() for script in script_tags)
        print(f"Page appears to have JavaScript content: {has_js_content}")

        # Look for any text containing "GEM/" which would indicate tender IDs
        gem_text = soup.find_all(string=lambda text: text and 'GEM/' in text)
        print(f"Found {len(gem_text)} text elements containing 'GEM/'")
        if len(gem_text) > 0:
            print("Sample GEM text:", gem_text[0].strip())

except Exception as e:
    print(f"Error: {e}")