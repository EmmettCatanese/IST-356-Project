from io import StringIO
import pandas as pd
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
            browser = p.chromium.launch(headless=False, slow_mo=500)
            page = browser.new_page()
        
            page.goto(f"https://www.kbb.com/toyota/prius/2020/")

            table = page.locator("#styles > div > div.argo-content-block.overflow-hidden > div > div > div.css-16sizff > table")
            table.wait_for(state="attached", timeout=15000)

            html = table.evaluate("el => el.outerHTML")
            browser.close()
        

print(pd.read_html(StringIO(html))[0].drop(columns=["Unnamed: 0", "Unnamed: 5"]))