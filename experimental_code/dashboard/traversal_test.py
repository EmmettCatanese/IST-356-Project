import json
from scrape_pydoll import scrape_trims
from time import sleep
from random import uniform

make = "Toyota"
model = "Prius"

with open("vehicle_list.json", "r") as f:
    data = json.load(f)

years = data[make][model]

for i in years:
    print(scrape_trims(make, model, i))
    sleep(uniform(0.5, 1.5))