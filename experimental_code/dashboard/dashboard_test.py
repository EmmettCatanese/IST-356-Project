import streamlit as st
import json
from module.scrape import scrape_trims

with open("Project/vehicle_list.json", "r") as f:
    data = json.load(f)

year = False

make = st.selectbox("Select a make", list(data), index = None)

if make:
    models = data[make]
    model = st.selectbox("Select a model", list(models), index = None)

if model:
    years = models[model]
    year = st.selectbox("Select a year", list(years), index = None)

# This would work but because of the file hierarchy I have setup right now it doesn't, but it would

if year:
    st.dataframe(scrape_trims(make, model, year))