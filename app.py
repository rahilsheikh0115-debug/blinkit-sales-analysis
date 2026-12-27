import streamlit as st
import pandas as pd
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Blinkit Sales Analysis",
    page_icon="🛒",
    layout="wide"
)

# Dashboard title
st.title("🛒 Blinkit Sales Analysis Dashboard")

# Load Excel dataset
file_path = (
    Path(__file__).parent
    / "data"
    / "BlinkIT Grocery Data.xlsx"
)

df = pd.read_excel(file_path)

# Clean column names
df.columns = df.columns.str.strip()

# Sidebar filters
st.sidebar.header("Filter Options")

location = st.sidebar.multiselect(
    "Outlet Location",
    sorted(df["Outlet Location Type"].dropna().unique())
)

outlet_size = st.sidebar.multiselect(
    "Outlet Size",
    sorted(df["Outlet Size"].dropna().unique())
)

item_type = st.sidebar.multiselect(
    "Item Type",
    sorted(df["Item Type"].dropna().unique())
)

# Apply filters
filtered_df = df.copy()

if location:
    filtered_df = filtered_df[
        filtered_df["Outlet Location Type"].isin(location)
    ]

if outlet_size:
    filtered_df = filtered_df[
        filtered_df["Outlet Size"].isin(outlet_size)
    ]

if item_type:
    filtered_df = filtered_df[
        filtered_df["Item Type"].isin(item_type)
    ]

# Empty data check
if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# Calculate KPIs
total_sales = filtered_df["Sales"].sum()
average_sales = filtered_df["Sales"].mean()
total_items = len(filtered_df)
average_rating = filtered_df["Rating"].mean()

# Display KPIs
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Average Sales", f"${average_sales:,.2f}")
col3.metric("Total Items", f"{total_items:,}")
col4.metric("Average Rating", f"{average_rating:.2f}")

st.divider()

# Sales by item type
st.subheader("Sales by Item Type")

item_sales = (
    filtered_df.groupby("Item Type")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(item_sales)

# Two charts side by side
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Outlet Location")

    location_sales = (
        filtered_df.groupby("Outlet Location Type")["Sales"]
        .sum()
    )

    st.bar_chart(location_sales)

with col2:
    st.subheader("Sales by Outlet Size")

    size_sales = (
        filtered_df.groupby("Outlet Size")["Sales"]
        .sum()
    )

    st.bar_chart(size_sales)

# More charts
col3, col4 = st.columns(2)

with col3:
    st.subheader("Sales by Fat Content")

    fat_sales = (
        filtered_df.groupby("Item Fat Content")["Sales"]
        .sum()
    )

    st.bar_chart(fat_sales)

with col4:
    st.subheader("Sales by Outlet Type")

    outlet_sales = (
        filtered_df.groupby("Outlet Type")["Sales"]
        .sum()
    )

    st.bar_chart(outlet_sales)

st.divider()

# Dataset information
st.subheader("📋 Dataset Information")

info1, info2 = st.columns(2)

info1.metric("Total Rows", filtered_df.shape[0])
info2.metric("Total Columns", filtered_df.shape[1])

# Dataset preview
st.subheader("Dataset Preview")

st.dataframe(
    filtered_df,
    width="stretch"
)

# Download filtered dataset
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data",
    data=csv,
    file_name="blinkit_filtered_data.csv",
    mime="text/csv"
)

st.caption("Blinkit Sales Analysis Project | Data Analytics")