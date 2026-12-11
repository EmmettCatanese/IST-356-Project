import streamlit as st
from scrape import scrape_trims
import seaborn as sns
import matplotlib.pyplot as plt


st.title("Test hehehe")

make = st.selectbox("Make/Manufacturer", ["Toyota", "Honda", "Ford"])
model = st.text_input("Model")
year = st.number_input("Year", step=1)

if make and model and year:
    st.write(f"You selected: {make} {model} {year}")
    
    df = scrape_trims(make, model, year)
    st.dataframe(df)

    fig, ax =  plt.subplots()
    ax = sns.barplot(data=df, x="Style", y="Fair Purchase Price")
    # This was the moment I realized that my data were strings and not numbers hehehe
    st.pyplot(fig)
