from io import StringIO
import pandas as pd
from playwright.sync_api import sync_playwright
from time import sleep

with sync_playwright() as p:
            browser = p.chromium.launch(channel="chrome",headless=False, slow_mo=500, args=["--disable-blink-features=AutomationControlled", "--use-angle=d3d11", "--enable-webgl","--no-sandbox"])
            page = browser.new_page()
            # I used this to figure out if my brower was being detected as a bot
            # I tried a ton of different stuff. Ultimately I think what solved it
            # Was switching from Chrome Test to Chrome Stable. I tried some other
            # Stuff which didn't really do anything.
            # The website below helped me see what my browser looked like from a
            # Website's perspective (remove channel="chrome" from the launch command to see the difference)
            
            # page.goto(f"https://bot.sannysoft.com/")
            page.goto(f"https://www.kbb.com/toyota/prius/2020/")
            sleep(30)

            browser.close()