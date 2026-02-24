import streamlit as st
import pandas as pd

st.title("AI Relationship Compatibility Dashboard")
df = pd.read_csv("data/couples_dataset.csv")

st.write("Dataset Preview:")
st.dataframe(df.head(10))

st.bar_chart(df["compatibility_score"])