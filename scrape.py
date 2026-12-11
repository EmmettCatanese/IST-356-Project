from io import StringIO
import random
from time import sleep
import pandas as pd
from pydoll.sync import Chrome
from playwright.sync_api import sync_playwright


def crawl_site(make, model, year):
    path = f"cache/{make}-{model}-{year}.html"
    try:
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()
        return path
    
    except FileNotFoundError:
        with Chrome() as browser:
            tab = browser.start()
            tab.go_to(f"https://www.kbb.com/{make}/{model}/{year}/")

            sleep(random.uniform(0.5, 3.0))
            tab.query('[data-testid="values-and-prices-module"] table tbody tr', timeout=15)

            html = tab.page_source()
            with open(path, "w", encoding="utf-8") as f:
                f.write(html)
        return path

def scrape_trims(make: str, model: str, year: int) -> pd.DataFrame:
    path = f"cache/{make}-{model}-{year}.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless = False)
        page = browser.new_page(java_script_enabled=False)
        page.set_content(html)
        table_html = page.locator('[data-testid="values-and-prices-module"] table').first.evaluate("el => el.outerHTML", timeout=5000)
        browser.close()

    df = pd.read_html(StringIO(table_html))[0].drop(columns=["Unnamed: 0", "Unnamed: 5"])
    for i in df.columns:
                if i != "Style":
                    df[i] = pd.to_numeric(df[i].str.replace("$", "").str.replace(",", ""), errors = "coerce")
    return df

if __name__ == "__main__":
    print(crawl_site("Hyundai", "Sonata", 2020))
    print(scrape_trims("Hyundai", "Sonata", 2020))
    