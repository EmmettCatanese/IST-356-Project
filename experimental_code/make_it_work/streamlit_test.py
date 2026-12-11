import streamlit as st
from io import StringIO
import pandas as pd
from playwright.sync_api import sync_playwright
import seaborn as sns
import matplotlib.pyplot as plt


st.title("Test hehehe")

make = st.selectbox("Make/Manufacturer", ["Toyota", "Honda", "Ford"])
model = st.text_input("Model")
year = st.number_input("Year", step=1)

if make and model and year:
    st.write(f"You selected: {make} {model} {year}")

    with sync_playwright() as p:
            browser = p.chromium.launch(channel = "chrome", headless=False, slow_mo=500)
            page = browser.new_page()
        
            page.goto(f"https://www.kbb.com/toyota/prius/2020/")

            table = page.locator("#styles > div > div.argo-content-block.overflow-hidden > div > div > div.css-16sizff > table")
            table.wait_for(state="attached", timeout=15000)

            html = table.evaluate("el => el.outerHTML")
            browser.close()

    df = pd.read_html(StringIO(html))[0]
    
    st.dataframe(df)

    fig, ax =  plt.subplots()
    ax = sns.barplot(data=df, x="Style", y="Fair Purchase Price")
    # This was the moment I realized that my data were strings and not numbers which I will fix later
    st.pyplot(fig)
        
