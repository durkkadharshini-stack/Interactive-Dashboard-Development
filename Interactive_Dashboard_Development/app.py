import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Interactive Executive Dashboard", page_icon="📊", layout="wide")

DATA_FILE = Path(__file__).resolve().parent / "business_performance_data.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE, parse_dates=["Date"])
    return data

data = load_data()

st.title("📊 Interactive Executive Dashboard")
st.write("Explore business trends, regional performance, and department metrics using the filters.")

# Sidebar filters
st.sidebar.header("Dashboard Filters")
min_date = data["Date"].min().date()
max_date = data["Date"].max().date()
date_range = st.sidebar.date_input("Select date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)

regions = sorted(data["Region"].unique())
selected_regions = st.sidebar.multiselect("Select regions", regions, default=regions)

departments = sorted(data["Department"].unique())
selected_departments = st.sidebar.multiselect("Select departments", departments, default=departments)

filtered = data.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
    filtered = filtered[(filtered["Date"].dt.date >= start_date) & (filtered["Date"].dt.date <= end_date)]
filtered = filtered[
    filtered["Region"].isin(selected_regions) &
    filtered["Department"].isin(selected_departments)
]

if filtered.empty:
    st.warning("No data matches these filters. Please select a wider date range, region, or department.")
    st.stop()

# KPI cards
total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Orders"].sum()
target_achievement = (total_revenue / filtered["Target"].sum() * 100) if filtered["Target"].sum() else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
k2.metric("Total Profit", f"₹{total_profit:,.0f}")
k3.metric("Total Orders", f"{total_orders:,}")
k4.metric("Target Achievement", f"{target_achievement:.1f}%")

st.divider()

# Trend chart
monthly = filtered.groupby(pd.Grouper(key="Date", freq="MS"), as_index=False)[["Revenue", "Profit"]].sum()
left, right = st.columns(2)
with left:
    st.subheader("Trends Over Time")
    trend = monthly.melt(id_vars="Date", value_vars=["Revenue", "Profit"],
                         var_name="Metric", value_name="Amount")
    fig_trend = px.line(trend, x="Date", y="Amount", color="Metric", markers=True,
                        title="Monthly Revenue and Profit")
    st.plotly_chart(fig_trend, use_container_width=True)

with right:
    st.subheader("Regional Performance")
    regional = filtered.groupby("Region", as_index=False)[["Revenue", "Profit"]].sum()
    fig_region = px.bar(regional, x="Region", y="Revenue", color="Region",
                        title="Revenue by Region", text_auto=".2s")
    st.plotly_chart(fig_region, use_container_width=True)

# Department comparison
st.subheader("Department Performance")
dept = filtered.groupby("Department", as_index=False)[["Revenue", "Profit", "Orders", "Target"]].sum()
fig_dept = px.bar(dept, x="Department", y=["Revenue", "Target"], barmode="group",
                  title="Department Revenue vs Target")
st.plotly_chart(fig_dept, use_container_width=True)

# Data table
with st.expander("View filtered data"):
    st.dataframe(filtered.sort_values("Date", ascending=False), use_container_width=True)

st.caption("Educational demo dashboard using a generated sample dataset. Values are illustrative, not real company results.")
