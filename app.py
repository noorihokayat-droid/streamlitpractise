import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

# Read Excel file
df = pd.read_excel(
    r"E:\tops\data_analytics\module-3-python\project\weekly-sales-app-sreamlit\Weekly_Sales_Summary.xlsx",
    sheet_name="SalesData"
)

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check required columns
if "Sales" not in df.columns:
    st.error("Sales column not found!")
    st.write("Available Columns:", df.columns.tolist())
    st.stop()

# Convert Sales column to numeric values
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df = df.dropna(subset=["Sales"])

if df.empty:
    st.error("No valid sales data found!")
    st.stop()

# Calculate total sales
total_sales = df["Sales"].sum()

# Create DataFrame
df1 = pd.DataFrame(df)

# Dashboard title
st.title("Weekly Sales Report App 📃🚀📃")

st.write("100% Best Accurate Result")

st.success("✔ Report Generated In Dashboard Successfully!!!")

#create a kpi card
col1 , col2 , col3 , col4=st.columns(4)
with col1:
    st.metric(
        label= "total sales ₹",
        value=f"{total_sales}"
    )

# with col1:
#     st.metric(
#         label= "total sales ₹",
#         value=f"{total_sales}"
#     )

st.header("Weekly Sales App 👉")

# Metric
st.metric(
    label="Total Weekly Sales",
    value=f"Total Sales: {total_sales:g} Units"
)

# Warning message
st.warning(
    "⚠ All Mathematical Calculations come from Excel Dataset using Pandas"
)

# Mathematical calculations
st.divider()

st.header("All Mathematical Calculations")

st.write(f"Total Weekly Sales : {df['Sales'].sum():g}")

st.write(f"Total Weekly Max Sales : {df['Sales'].max():g}")

st.write(f"Total Weekly Min Sales : {df['Sales'].min():g}")

st.write(f"Total Weekly Mean Sales : {df['Sales'].mean():.2f}")

st.write(f"Total Weekly Mode Sales : {statistics.mode(df['Sales'])}")

st.write(f"Total Weekly Median Sales : {statistics.median(df['Sales'])}")

if len(df) >= 2:
    st.write(
        f"Total Weekly Standard Deviation : {statistics.stdev(df['Sales']):.2f}"
    )
else:
    st.write("Standard Deviation : Not enough data")

# Tabular layout
st.divider()

st.header("Total Sales Report in Tabular Layout 📃")

st.write("Display All Excel Dataset")

st.table(df)

# Weekly sales pie chart
st.divider()

st.header("Weekly Sales Analysis Chart 📊")

pie_fig = px.pie(
    df1,
    names="Day",
    values="Sales",
    hole=0.3,
    title="Weekly Wise Sales Report"
)

# Display chart
st.plotly_chart(
    pie_fig,
    use_container_width=True
)