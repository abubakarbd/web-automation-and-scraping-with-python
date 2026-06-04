from playwright.sync_api import sync_playwright


url = 'https://google.com'

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    
    page = browser.new_page()
    page.goto(url)
    
    
    print(page.title())
    
    browser.close()