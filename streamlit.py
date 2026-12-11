import json
import plotly.express as px
import streamlit as st
from combine import comb_years
from scrape import crawl_site, scrape_trims

with open("vehicle_list.json", "r") as f:
    data = json.load(f)

@st.cache_data
def load_graph_data(type, make, model):
    return comb_years(type, make, model)


model = False

st.title("Emmett Blue Book")

make = st.selectbox("Select a make", list(data), index = None)

if make:
    models = data[make]
    model = st.selectbox("Select a model", list(models), index = None)

if model:
    type = st.selectbox("Pick a type of price to visualize", ["Fair Purchase Price", "Private Party Value", "Trade-In Value"], index = None)

    if type:
        with st.spinner("Scraping + loading data..."):
            df = load_graph_data(type, make, model)

        fig = px.line(df, markers=True, labels={"index": "Year", "value": f"{type} ($)", "variable": "Trim"})
        st.plotly_chart(fig)
        years = models[model]
        year = st.selectbox("Select a year", list(years), index = None)

        if year:
            crawl_site(make, model, year)
            df = scrape_trims(make, model, year)
            st.bar_chart(df.set_index("Style"), stack=False)