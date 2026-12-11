import json
import pandas as pd
from scrape import scrape_trims, crawl_site

with open("vehicle_list.json", "r") as f:
    data = json.load(f)
    
def comb_years(col, make, model):
    rows = []
    years = data[make][model]
    for i in years:
        try:
            crawl_site(make, model, i)
            df = scrape_trims(make, model, i)
            df["Year"] = i
            rows.append(df)
        except:
            pass

    df = pd.concat(rows).pivot(index="Year", columns="Style", values=col).sort_index()
    return df

if __name__ == "__main__":
    print(comb_years("Fair Purchase Price", "toyota", "camry"))