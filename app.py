import pandas as pd
import streamlit as st

st.set_page_config(page_title="Store KPI Dashboard", layout="wide")
st.title("Store KPI Dashboard")


@st.cache_data  # load the CSV only once, not on every rerun
def load_data():
    df = pd.read_csv("sales_data.csv", parse_dates=["date"])
    # Shift all dates so that the newest day in the data is always "yesterday"
    yesterday = pd.Timestamp.today().normalize() - pd.Timedelta(days=1)
    df["date"] = df["date"] + (yesterday - df["date"].max())
    return df


df = load_data()

# ---------- Filter (sidebar) ----------
filter_type = st.sidebar.radio("Filter by", ["Region", "Category"])
column = filter_type.lower()                                  # "region" or "category"
options = ["All"] + sorted(df[column].unique())
choice = st.sidebar.selectbox(f"Select {filter_type}", options)

if choice != "All":
    df = df[df[column] == choice]                             # everything below uses the filtered data

# ---------- KPIs for yesterday ----------
yesterday = df["date"].max()
df_yesterday = df[df["date"] == yesterday]

revenue = df_yesterday["revenue"].sum()
orders = len(df_yesterday)                                    # one row = one order
avg_order_value = revenue / orders if orders > 0 else 0

st.subheader(f"Yesterday ({yesterday:%d.%m.%Y})")
col1, col2, col3 = st.columns(3)
col1.metric("Total revenue", f"€{revenue:,.2f}")
col2.metric("Number of orders", orders)
col3.metric("Average order value", f"€{avg_order_value:,.2f}")

# ---------- Line chart: daily revenue, last 30 days ----------
last_30 = df[df["date"] > yesterday - pd.Timedelta(days=30)]
daily_revenue = last_30.groupby("date")["revenue"].sum()

st.subheader("Daily revenue – last 30 days")
st.line_chart(daily_revenue, y_label="Revenue (€)")

# ---------- Bar chart: revenue by category ----------
category_revenue = last_30.groupby("category")["revenue"].sum().sort_values(ascending=False)

st.subheader("Revenue by product category – last 30 days")
st.bar_chart(category_revenue, y_label="Revenue (€)")
