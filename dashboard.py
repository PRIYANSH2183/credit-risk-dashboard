import streamlit as st
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("test.csv")   # you already have test.csv

st.title("📊 Sales Analytics Dashboard")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# KPI
total_revenue = df['Revenue'].sum()
st.metric("Total Revenue", f"₹{total_revenue}")

# Monthly trend
df['Month'] = df['Date'].dt.to_period('M').astype(str)
monthly = df.groupby('Month')['Revenue'].sum().reset_index()

fig1 = px.line(monthly, x='Month', y='Revenue', title="Monthly Revenue Trend")
st.plotly_chart(fig1)

# Top products
product_sales = df.groupby('Product')['Revenue'].sum().reset_index()

fig2 = px.bar(product_sales, x='Product', y='Revenue', title="Top Products")
st.plotly_chart(fig2)