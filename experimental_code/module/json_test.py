import json
from scrape import scrape_trims
from time import sleep
from random import uniform

make = "Toyota"
model = "Prius"

with open("Project/vehicle_list.json", "r") as f:
    data = json.load(f)

years = data[make][model]

print(years)

for i in years:
    print(scrape_trims(make, model, i))
    sleep(uniform(0.5, 1.5))