from importlib.resources import path
from io import StringIO
import random
from time import sleep
import pandas as pd
from pydoll.sync import Chrome

def scrape_trims(make, model, year):
    try:
        with open(f"cache/{make}-{model}-{year}.json", "r") as f:
            df = pd.read_json(f)
            return df
    except FileNotFoundError:
        with Chrome() as browser:
            tab = browser.start()
            tab.go_to(f"https://www.kbb.com/{make}/{model}/{year}/")

            sleep(random.uniform(0.5, 2.0))

            table = tab.query('[data-testid="values-and-prices-module"] table', timeout=5)
            html = table.inner_html()

        df = pd.read_html(StringIO(html))[0].drop(columns=["Unnamed: 0", "Unnamed: 5"])
        for i in df.columns:
            if i != "Style":
                df[i] = pd.to_numeric(df[i].str.replace("$", "").str.replace(",", ""))
        df.to_json(f"cache/{make}-{model}-{year}.json", orient="records")
        return df

if __name__ == "__main__":
    print(scrape_trims("Hyundai", "Sonata", 2020))