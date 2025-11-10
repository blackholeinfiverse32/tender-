import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import chromedriver_autoinstaller
import re
import base64
from PIL import Image
import io
import cv2
import numpy as np
try:
    import pytesseract
except:
    pytesseract = None

class TenderScraper:
    def __init__(self):
        self.options = Options()
        self.options.add_argument("--headless")
        self.options.add_argument("--no-sandbox")
        self.options.add_argument("--disable-dev-shm-usage")
        self.options.add_argument("--disable-blink-features=AutomationControlled")
        chromedriver_autoinstaller.install()

    def scrape_gem(self, max_pages=10):
        driver = webdriver.Chrome(options=self.options)
        tenders = []
        
        try:
            print(f"Starting GEM scraper for {max_pages} pages...")
            
            for page in range(1, max_pages + 1):
                url = f"https://bidplus.gem.gov.in/all-bids#page-{page}"
                print(f"Scraping page {page}/{max_pages}: {url}")
                driver.get(url)
                time.sleep(4)
                
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "card"))
                )
                
                cards = driver.find_elements(By.CLASS_NAME, "card")
                print(f"Found {len(cards)} cards on page {page}")
                
                for idx, card in enumerate(cards):
                    try:
                        bid_no_elem = card.find_element(By.CSS_SELECTOR, ".bid_no .bid_no_hover")
                        bid_no = bid_no_elem.text.strip()
                        link = bid_no_elem.get_attribute("href")
                        
                        items_elem = card.find_element(By.XPATH, ".//strong[text()='Items:']/following-sibling::a")
                        items = items_elem.get_attribute("data-content") or items_elem.text.strip()
                        
                        dept_elem = card.find_element(By.XPATH, ".//strong[text()='Department Name And Address:']/ancestor::div[@class='row']/following-sibling::div[@class='row']")
                        dept = dept_elem.text.strip()
                        
                        end_date_elem = card.find_element(By.CLASS_NAME, "end_date")
                        end_date = end_date_elem.text.strip()
                        
                        start_date_elem = card.find_element(By.CLASS_NAME, "start_date")
                        start_date = start_date_elem.text.strip()
                        
                        quantity = ""
                        try:
                            qty_elem = card.find_element(By.XPATH, ".//strong[text()='Quantity:']/parent::div")
                            quantity = qty_elem.text.replace("Quantity:", "").strip()
                        except:
                            pass
                        
                        tender = {
                            "tender_id": bid_no,
                            "organization": dept,
                            "category": items,
                            "location": self._extract_location(dept),
                            "value": 0,
                            "deadline": self._parse_date(end_date),
                            "start_date": self._parse_date(start_date),
                            "description": f"{items} - Quantity: {quantity}",
                            "link": f"https://bidplus.gem.gov.in{link}" if link and link.startswith("/") else link
                        }
                        tenders.append(tender)
                        print(f"  Extracted tender {idx+1}: {bid_no}")
                        
                    except Exception as e:
                        print(f"  Error extracting card {idx+1}: {e}")
                        continue
                
                print(f"Page {page} complete - Total tenders: {len(tenders)}")
                
        except Exception as e:
            print(f"Error during scraping: {e}")
        finally:
            driver.quit()
        
        print(f"Scraping complete! Total tenders collected: {len(tenders)}")
        return tenders

    def _parse_date(self, date_str):
        if not date_str:
            return ""
        try:
            for fmt in ['%d-%m-%Y %I:%M %p', '%d-%m-%Y', '%d/%m/%Y', '%Y-%m-%d']:
                try:
                    parsed = datetime.strptime(date_str.strip(), fmt)
                    return parsed.strftime('%Y-%m-%d')
                except:
                    continue
        except:
            pass
        return date_str
    
    def _extract_location(self, text):
        locations = ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata", "Hyderabad", 
                     "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Chandigarh", "Bhopal"]
        for loc in locations:
            if loc.lower() in text.lower():
                return loc
        return "India"

    def _solve_captcha(self, driver):
        try:
            captcha_img = driver.find_element(By.ID, "captchaImage")
            img_src = captcha_img.get_attribute("src")
            
            if img_src.startswith("data:image"):
                img_data = img_src.split(",")[1]
                img_bytes = base64.b64decode(img_data)
                img = Image.open(io.BytesIO(img_bytes))
                
                img_np = np.array(img)
                gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)
                _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV)
                
                if pytesseract:
                    captcha_text = pytesseract.image_to_string(thresh, config='--psm 7 -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ')
                    captcha_text = captcha_text.strip().replace(" ", "")
                    return captcha_text[:6]
                else:
                    return None
        except Exception as e:
            print(f"  CAPTCHA error: {e}")
            return None
    
    def scrape_etenders_with_captcha(self, max_pages=10, captcha_text=None):
        options = Options()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        driver = webdriver.Chrome(options=options)
        tenders = []
        
        try:
            print(f"Starting eTenders scraper with provided CAPTCHA...")
            driver.get("https://eprocure.gov.in/eprocure/app?page=FrontEndLatestActiveTenders&service=page")
            time.sleep(5)
            
            if captcha_text:
                try:
                    captcha_input = driver.find_element(By.ID, "captchaText")
                    captcha_input.send_keys(captcha_text)
                    time.sleep(1)
                    
                    submit_btn = driver.find_element(By.XPATH, "//input[@type='submit' or @type='button']")
                    submit_btn.click()
                    time.sleep(5)
                    print("  CAPTCHA submitted")
                except Exception as e:
                    print(f"  CAPTCHA error: {e}")
            
            for page in range(max_pages):
                print(f"Scraping page {page+1}/{max_pages}")
                
                try:
                    WebDriverWait(driver, 20).until(
                        EC.presence_of_element_located((By.ID, "table"))
                    )
                except:
                    print("  Table not found")
                    break
                
                rows = driver.find_elements(By.CSS_SELECTOR, "#table tbody tr[class*='even'], #table tbody tr[class*='odd']")
                print(f"Found {len(rows)} rows")
                
                for idx, row in enumerate(rows):
                    try:
                        cells = row.find_elements(By.TAG_NAME, "td")
                        if len(cells) < 6:
                            continue
                        
                        published_date = cells[1].text.strip()
                        closing_date = cells[2].text.strip()
                        
                        title_cell = cells[4]
                        try:
                            link_elem = title_cell.find_element(By.TAG_NAME, "a")
                            title = link_elem.text.strip()
                            link = link_elem.get_attribute("href")
                        except:
                            title = title_cell.text.strip()
                            link = ""
                        
                        full_text = title_cell.text.strip()
                        lines = [l.strip() for l in full_text.split("\n") if l.strip()]
                        tender_id = lines[1].strip("[]") if len(lines) > 1 else lines[0] if lines else "N/A"
                        
                        organization = cells[5].text.strip()
                        value_text = cells[6].text.strip() if len(cells) > 6 else "0"
                        value = self._parse_value(value_text)
                        
                        tender = {
                            "tender_id": tender_id,
                            "organization": organization,
                            "category": title,
                            "location": self._extract_location(organization),
                            "value": value,
                            "deadline": self._parse_date(closing_date),
                            "start_date": self._parse_date(published_date),
                            "description": title,
                            "link": f"https://eprocure.gov.in{link}" if link and link.startswith("/") else link if link else ""
                        }
                        tenders.append(tender)
                        print(f"  Extracted: {tender_id}")
                        
                    except Exception as e:
                        continue
                
                print(f"Page {page+1} complete - Total: {len(tenders)}")
                
                if page < max_pages - 1:
                    try:
                        next_btn = driver.find_element(By.ID, "loadNext")
                        driver.execute_script("arguments[0].click();", next_btn)
                        time.sleep(5)
                    except:
                        print("  No next page")
                        break
                
        except Exception as e:
            print(f"Error: {e}")
        finally:
            driver.quit()
        
        print(f"Complete! Total: {len(tenders)}")
        return tenders
    
    def scrape_etenders(self, max_pages=10):
        options = Options()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        driver = webdriver.Chrome(options=options)
        tenders = []
        
        try:
            print(f"Starting eTenders scraper for {max_pages} pages...")
            driver.get("https://eprocure.gov.in/eprocure/app?page=FrontEndLatestActiveTenders&service=page")
            time.sleep(5)
            
            try:
                captcha_input = driver.find_element(By.ID, "captchaText")
                print("  CAPTCHA detected, solving...")
                
                captcha_text = self._solve_captcha(driver)
                if captcha_text:
                    print(f"  CAPTCHA solved: {captcha_text}")
                    captcha_input.send_keys(captcha_text)
                    time.sleep(1)
                    
                    submit_btn = driver.find_element(By.XPATH, "//input[@type='submit' or @type='button']")
                    submit_btn.click()
                    time.sleep(5)
                else:
                    print("  CAPTCHA solving failed, using manual mode")
                    print("  Please solve CAPTCHA manually in the browser window...")
                    time.sleep(30)
            except:
                print("  No CAPTCHA found")
                pass
            
            time.sleep(3)
            
            for page in range(max_pages):
                print(f"Scraping page {page+1}/{max_pages}")
                
                try:
                    WebDriverWait(driver, 20).until(
                        EC.presence_of_element_located((By.ID, "table"))
                    )
                except:
                    print("  Table not found")
                    break
                
                html = driver.page_source
                rows = driver.find_elements(By.CSS_SELECTOR, "#table tbody tr[class*='even'], #table tbody tr[class*='odd']")
                print(f"Found {len(rows)} rows")
                
                for idx, row in enumerate(rows):
                    try:
                        cells = row.find_elements(By.TAG_NAME, "td")
                        if len(cells) < 6:
                            continue
                        
                        published_date = cells[1].text.strip()
                        closing_date = cells[2].text.strip()
                        
                        title_cell = cells[4]
                        try:
                            link_elem = title_cell.find_element(By.TAG_NAME, "a")
                            title = link_elem.text.strip()
                            link = link_elem.get_attribute("href")
                        except:
                            title = title_cell.text.strip()
                            link = ""
                        
                        full_text = title_cell.text.strip()
                        lines = [l.strip() for l in full_text.split("\n") if l.strip()]
                        tender_id = lines[1].strip("[]") if len(lines) > 1 else lines[0] if lines else "N/A"
                        
                        organization = cells[5].text.strip()
                        value_text = cells[6].text.strip() if len(cells) > 6 else "0"
                        value = self._parse_value(value_text)
                        
                        tender = {
                            "tender_id": tender_id,
                            "organization": organization,
                            "category": title,
                            "location": self._extract_location(organization),
                            "value": value,
                            "deadline": self._parse_date(closing_date),
                            "start_date": self._parse_date(published_date),
                            "description": title,
                            "link": f"https://eprocure.gov.in{link}" if link and link.startswith("/") else link if link else ""
                        }
                        tenders.append(tender)
                        print(f"  Extracted: {tender_id}")
                        
                    except Exception as e:
                        continue
                
                print(f"Page {page+1} complete - Total: {len(tenders)}")
                
                if page < max_pages - 1:
                    try:
                        next_btn = driver.find_element(By.ID, "loadNext")
                        driver.execute_script("arguments[0].click();", next_btn)
                        time.sleep(5)
                        
                        try:
                            captcha_input = driver.find_element(By.ID, "captchaText")
                            captcha_text = self._solve_captcha(driver)
                            if captcha_text:
                                captcha_input.clear()
                                captcha_input.send_keys(captcha_text)
                                submit_btn = driver.find_element(By.XPATH, "//input[@type='submit' or @type='button']")
                                submit_btn.click()
                                time.sleep(5)
                        except:
                            pass
                    except:
                        print("  No next page")
                        break
                
        except Exception as e:
            print(f"Error: {e}")
        finally:
            driver.quit()
        
        print(f"Complete! Total: {len(tenders)}")
        return tenders
    
    def _parse_value(self, value_text):
        if not value_text or value_text == "NA":
            return 0
        try:
            return float(value_text.replace(",", "").replace("₹", "").strip())
        except:
            return 0
    
    def scrape_all_sources(self, max_per_source=25):
        all_tenders = []
        gem_tenders = self.scrape_gem(max_per_source)
        all_tenders.extend(gem_tenders)
        etenders = self.scrape_etenders(max_per_source)
        all_tenders.extend(etenders)
        return all_tenders
