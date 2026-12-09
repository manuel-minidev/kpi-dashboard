import pandas as pd
import streamlit as st

st.title("Store KPI Dashboard")

df = pd.read_csv("sales_data.csv")

region = st.selectbox("Region", ["All", "North", "South", "East", "West"])
if region != "All":
    df = df[df["region"] == region]

yesterday = df[df["date"] == "2026-12-08"]
st.metric("Revenue yesterday", round(yesterday["revenue"].sum(), 2))
st.metric("Orders yesterday", len(yesterday))
st.metric("Average order value yesterday", round(yesterday["revenue"].mean(), 2))

st.line_chart(df.groupby("date")["revenue"].sum())
st.bar_chart(df.groupby("category")["revenue"].sum())
