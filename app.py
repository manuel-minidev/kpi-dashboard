import pandas as pd
import streamlit as st

st.title("Store KPI Dashboard")

# Load the dummy sales data (one row = one order)
df = pd.read_csv("sales_data.csv", parse_dates=["date"])

# The data ends on "yesterday", so the latest date in the file is yesterday
yesterday = df["date"].max()
start_30_days = yesterday - pd.Timedelta(days=29)

# Filter: region selectbox that updates everything below
region = st.selectbox("Region", ["All"] + sorted(df["region"].unique()))
if region != "All":
    df = df[df["region"] == region]

# KPIs for yesterday
df_yesterday = df[df["date"] == yesterday]
total_revenue = df_yesterday["revenue"].sum()
num_orders = len(df_yesterday)
avg_order_value = total_revenue / num_orders if num_orders > 0 else 0

st.subheader(f"Yesterday ({yesterday.date()})")
col1, col2, col3 = st.columns(3)
col1.metric("Total revenue", f"€{total_revenue:,.2f}")
col2.metric("Number of orders", num_orders)
col3.metric("Average order value", f"€{avg_order_value:,.2f}")

# Only keep the last 30 days for the charts
df_30 = df[df["date"] >= start_30_days]

# Line chart: daily revenue over the last 30 days
st.subheader("Daily revenue (last 30 days)")
daily_revenue = df_30.groupby("date")["revenue"].sum()
st.line_chart(daily_revenue)

# Bar chart: revenue by product category
st.subheader("Revenue by product category (last 30 days)")
category_revenue = df_30.groupby("category")["revenue"].sum()
st.bar_chart(category_revenue)
