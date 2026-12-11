from io import StringIO
import pandas as pd
from playwright.sync_api import sync_playwright

def scrape_trims(make: str, model: str, year: int) -> pd.DataFrame:
    try:
        with open(f"{make}-{model}-{year}.json", "r") as f:
            df = pd.read_json(f)
            return(df)
    except FileNotFoundError:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel = "chrome", headless=False, slow_mo=500)
            page = browser.new_page()
        
            page.goto(f"https://www.kbb.com/{make}/{model}/{year}/", wait_until="domcontentloaded")

            table = page.locator("#styles > div > div.argo-content-block.overflow-hidden > div > div > div.css-16sizff > table")
            table.wait_for(state="attached", timeout=15000)

            html = table.evaluate("el => el.outerHTML")
            browser.close()

        df = pd.read_html(StringIO(html))[0].drop(columns=["Unnamed: 0", "Unnamed: 5"])

        for i in df.columns.tolist():
            if i != "Style":
                df[i] = pd.to_numeric(df[i].str.replace("$", "").str.replace(",", ""))
        
        df.to_json(f"Project/experimental/module/{make}-{model}-{year}.json", orient="records")
        
        return(df)

if __name__ == "__main__":
    print(scrape_trims("toyota", "prius", 2020))