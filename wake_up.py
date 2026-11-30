import os
from playwright.sync_api import sync_playwright

URL = os.environ.get("STREAMLIT_URL")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(URL, wait_until="networkidle")
    
    # Wait briefly to let Streamlit's status screen render
    page.wait_for_timeout(5000)
    
    # Look for the wake-up button and click it if the app is asleep
    wake_button = page.locator("button:has-text('Yes, get this app back up')")
    if wake_button.count() > 0:
        print("App is sleeping. Clicking wake-up button...")
        wake_button.click()
        page.wait_for_timeout(15000) # Give the container time to boot
    else:
        print("App is already awake.")
        
    browser.close()
