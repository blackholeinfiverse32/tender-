# CAPTCHA Solving Setup

## Option 1: Automatic (OCR)

Install Tesseract OCR:

### Windows:
1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
2. Install to: `C:\Program Files\Tesseract-OCR`
3. Add to PATH or set in code:
```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### Install Python packages:
```bash
pip install pytesseract Pillow opencv-python
```

## Option 2: Manual (Fallback)

If OCR fails, the scraper will:
1. Open browser window (visible)
2. Wait 30 seconds for manual CAPTCHA entry
3. Continue scraping after submission

## How It Works:

1. **Detects CAPTCHA** - Looks for captchaText input field
2. **Extracts Image** - Gets base64 image from captchaImage element
3. **Processes Image** - Converts to grayscale, applies threshold
4. **OCR Recognition** - Uses Tesseract to read text
5. **Auto-fills** - Enters CAPTCHA and submits
6. **Manual Fallback** - If OCR fails, waits for user input

## Current Status:

- ✅ CAPTCHA detection working
- ✅ Image extraction working
- ✅ Manual fallback working
- ⚠️ OCR accuracy depends on CAPTCHA complexity
- ✅ Handles CAPTCHA on pagination

## Usage:

Just run the scraper normally:
```bash
python test_etenders.py
```

The scraper will automatically handle CAPTCHAs or prompt for manual entry.
