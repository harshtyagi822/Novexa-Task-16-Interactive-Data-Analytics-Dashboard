import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(
    page_title="Novexa Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding-top: 2rem;
    }
    .stMetric {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 15px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    h1 {
        color: #1a1a2e;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    h2 {
        color: #16213e;
        font-size: 1.5rem;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #e94560;
        padding-bottom: 0.5rem;
    }
    h3 {
        color: #0f3460;
        font-size: 1.2rem;
        font-weight: 600;
    }
    .insight-box {
        background-color: #f0f4f8;
        border-left: 4px solid #e94560;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    .recommendation-box {
        background-color: #e8f5e9;
        border-left: 4px solid #2e7d32;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Load and Clean Data
@st.cache_data
def load_data():
    df = pd.read_csv("dataset/dataset.csv")
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Ship_Date"] = pd.to_datetime(df["Ship_Date"])
    df = df.drop_duplicates()
    df = df.dropna(subset=["Order_ID", "Sales", "Profit", "Category", "Region"])
    df["Order_Year"] = df["Order_Date"].dt.year
    df["Order_Month"] = df["Order_Date"].dt.month
    df["Order_Month_Name"] = df["Order_Date"].dt.strftime("%B")
    df["Profit_Margin"] = np.where(df["Sales"] == 0, 0, (df["Profit"] / df["Sales"]) * 100)
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("Dashboard Filters")
st.sidebar.markdown("---")

# Date Range Filter
min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()
date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) == 2:
    start_date, end_date = date_range
    df = df[(df["Order_Date"].dt.date >= start_date) & (df["Order_Date"].dt.date <= end_date)]

# Region Filter
regions = st.sidebar.multiselect(
    "Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)
if regions:
    df = df[df["Region"].isin(regions)]

# Segment Filter
segments = st.sidebar.multiselect(
    "Customer Segment",
    options=df["Segment"].unique(),
    default=df["Segment"].unique()
)
if segments:
    df = df[df["Segment"].isin(segments)]

# Category Filter
categories = st.sidebar.multiselect(
    "Product Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)
if categories:
    df = df[df["Category"].isin(categories)]

st.sidebar.markdown("---")
st.sidebar.info("Use the filters above to explore different slices of the data dynamically.")

# Main Title
st.title("📊 Novexa Technologies")
st.subheader("Interactive Sales & Profit Analytics Dashboard")
st.markdown("---")

# KPI Calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
avg_profit_margin = (df["Profit"].sum() / df["Sales"].sum()) * 100 if df["Sales"].sum() > 0 else 0
avg_order_value = df["Sales"].sum() / df["Order_ID"].nunique() if df["Order_ID"].nunique() > 0 else 0
total_quantity = df["Quantity"].sum()

# KPI Cards
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("💰 Total Revenue", f"${total_sales:,.2f}")
with col2:
    st.metric("📈 Total Profit", f"${total_profit:,.2f}")
with col3:
    st.metric("🛒 Total Orders", f"{total_orders:,}")
with col4:
    st.metric("📊 Profit Margin", f"{avg_profit_margin:.2f}%")
with col5:
    st.metric("💵 Avg Order Value", f"${avg_order_value:.2f}")

st.markdown("---")

# Trend Analysis
st.header("📅 Time-Based Trend Analysis")
col_t1, col_t2 = st.columns(2)

monthly_sales = df.groupby(["Order_Year", "Order_Month", "Order_Month_Name"]).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()
monthly_sales["YearMonth"] = monthly_sales["Order_Year"].astype(str) + "-" + monthly_sales["Order_Month"].astype(str).str.zfill(2)

fig_trend = px.line(
    monthly_sales,
    x="YearMonth",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True,
    template="plotly_white",
    labels={"Sales": "Sales ($)", "YearMonth": "Month"}
)
fig_trend.update_layout(title_x=0.5, height=350)
col_t1.plotly_chart(fig_trend, use_container_width=True)

fig_profit_trend = px.line(
    monthly_sales,
    x="YearMonth",
    y="Profit",
    title="Monthly Profit Trend",
    markers=True,
    template="plotly_white",
    labels={"Profit": "Profit ($)", "YearMonth": "Month"},
    line_shape="spline"
)
fig_profit_trend.update_layout(title_x=0.5, height=350)
col_t2.plotly_chart(fig_profit_trend, use_container_width=True)

# Category & Product Analysis
st.header("📦 Category & Product Analysis")
col_c1, col_c2 = st.columns(2)

category_sales = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index().sort_values("Sales", ascending=False)

fig_cat = px.bar(
    category_sales,
    x="Sales",
    y="Category",
    orientation="h",
    color="Category",
    title="Sales by Category",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Category": "Category"}
)
fig_cat.update_layout(title_x=0.5, height=350, showlegend=False)
col_c1.plotly_chart(fig_cat, use_container_width=True)

fig_cat_profit = px.bar(
    category_sales,
    x="Profit",
    y="Category",
    orientation="h",
    color="Category",
    title="Profit by Category",
    template="plotly_white",
    labels={"Profit": "Profit ($)", "Category": "Category"}
)
fig_cat_profit.update_layout(title_x=0.5, height=350, showlegend=False)
col_c2.plotly_chart(fig_cat_profit, use_container_width=True)

# Sub-Category Analysis
sub_cat_sales = df.groupby("Sub_Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index().sort_values("Sales", ascending=False)

fig_subcat = px.bar(
    sub_cat_sales,
    x="Sales",
    y="Sub_Category",
    orientation="h",
    color="Profit",
    color_continuous_scale="RdYlGn",
    title="Sub-Category Performance: Sales vs Profit",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Sub_Category": "Sub-Category"}
)
fig_subcat.update_layout(title_x=0.5, height=500)
st.plotly_chart(fig_subcat, use_container_width=True)

# Regional & Segment Analysis
st.header("🌍 Regional & Segment Analysis")
col_r1, col_r2 = st.columns(2)

region_perf = df.groupby("Region").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index().sort_values("Sales", ascending=False)

fig_reg = px.bar(
    region_perf,
    x="Region",
    y="Sales",
    color="Region",
    title="Sales by Region",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Region": "Region"}
)
fig_reg.update_layout(title_x=0.5, height=350, showlegend=False)
col_r1.plotly_chart(fig_reg, use_container_width=True)

segment_perf = df.groupby("Segment").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index().sort_values("Sales", ascending=False)

fig_seg = px.pie(
    segment_perf,
    names="Segment",
    values="Sales",
    title="Sales Distribution by Customer Segment",
    template="plotly_white",
    hole=0.4
)
fig_seg.update_layout(title_x=0.5, height=350)
col_r2.plotly_chart(fig_seg, use_container_width=True)

# Scatter Plot: Sales vs Profit by Region
fig_scatter = px.scatter(
    df,
    x="Sales",
    y="Profit",
    color="Region",
    size="Quantity",
    hover_data=["Category", "Sub_Category"],
    title="Sales vs Profit by Region (Bubble Chart)",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Profit": "Profit ($)"}
)
fig_scatter.update_layout(title_x=0.5, height=450)
st.plotly_chart(fig_scatter, use_container_width=True)

# Top & Bottom Performers
st.header("🏆 Top Performers & Underperformers")
col_p1, col_p2 = st.columns(2)

top_products = df.groupby("Product_Name").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index().sort_values("Sales", ascending=False).head(10)

fig_top = px.bar(
    top_products,
    x="Sales",
    y="Product_Name",
    orientation="h",
    color="Profit",
    color_continuous_scale="Viridis",
    title="Top 10 Products by Sales",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Product_Name": "Product"}
)
fig_top.update_layout(title_x=0.5, height=500, yaxis={"autorange": "reversed"})
col_p1.plotly_chart(fig_top, use_container_width=True)

loss_products = df.groupby("Product_Name").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index().sort_values("Profit", ascending=True).head(10)

fig_loss = px.bar(
    loss_products,
    x="Profit",
    y="Product_Name",
    orientation="h",
    color="Profit",
    color_continuous_scale="Reds",
    title="Top 10 Loss-Making Products",
    template="plotly_white",
    labels={"Profit": "Profit ($)", "Product_Name": "Product"}
)
fig_loss.update_layout(title_x=0.5, height=500, yaxis={"autorange": "reversed"})
col_p2.plotly_chart(fig_loss, use_container_width=True)

# Category Profit Margin
margin_df = df.groupby("Category")["Profit_Margin"].mean().reset_index().sort_values("Profit_Margin", ascending=False)
fig_margin = px.bar(
    margin_df,
    x="Category",
    y="Profit_Margin",
    color="Profit_Margin",
    color_continuous_scale="RdYlGn",
    title="Average Profit Margin by Category",
    template="plotly_white",
    labels={"Profit_Margin": "Profit Margin (%)", "Category": "Category"}
)
fig_margin.update_layout(title_x=0.5, height=400)
st.plotly_chart(fig_margin, use_container_width=True)

# Discount Impact Analysis
st.header("🏷️ Discount Impact Analysis")
col_d1, col_d2 = st.columns(2)

discount_impact = df.groupby("Discount").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order_ID", "nunique")
).reset_index()

fig_disc_sales = px.bar(
    discount_impact,
    x="Discount",
    y="Sales",
    title="Sales by Discount Level",
    template="plotly_white",
    labels={"Sales": "Sales ($)", "Discount": "Discount"}
)
fig_disc_sales.update_layout(title_x=0.5, height=350)
col_d1.plotly_chart(fig_disc_sales, use_container_width=True)

fig_disc_profit = px.bar(
    discount_impact,
    x="Discount",
    y="Profit",
    title="Profit by Discount Level",
    template="plotly_white",
    labels={"Profit": "Profit ($)", "Discount": "Discount"}
)
fig_disc_profit.update_layout(title_x=0.5, height=350)
col_d2.plotly_chart(fig_disc_profit, use_container_width=True)

# Business Insights & Recommendations
st.header("💡 Business Insights & Recommendations")
st.markdown("---")

col_i1, col_i2 = st.columns(2)
with col_i1:
    st.markdown("""<div class="insight-box"><h3>🔍 Key Insights</h3>
<ul>
<li><strong>Revenue Concentration:</strong> Technology leads in both sales and profit, contributing the most to overall revenue.</li>
<li><strong>Regional Dominance:</strong> The West region shows the highest sales volume, indicating strong market penetration.</li>
<li><strong>Segment Value:</strong> Consumer segment generates the largest share of sales, but Corporate offers higher average order values.</li>
<li><strong>Discount Risk:</strong> Higher discount levels (30-40%) correlate with reduced profit margins, suggesting over-discounting in some categories.</li>
<li><strong>Loss Drivers:</strong> Specific products in Furniture and Office Supplies show consistent losses, requiring strategic review.</li>
</ul></div>""", unsafe_allow_html=True)

with col_i2:
    st.markdown("""<div class="recommendation-box"><h3>📋 Recommendations</h3>
<ul>
<li><strong>Optimize Discount Strategy:</strong> Review discount thresholds above 20%; renegotiate supplier terms for loss-making products.</li>
<li><strong>Regional Expansion:</strong> Leverage West region best practices to boost Central and South region performance.</li>
<li><strong>Product Portfolio:</strong> Phase out or restock chronically loss-making products; promote Technology accessories with high margins.</li>
<li><strong>Customer Targeting:</strong> Develop targeted campaigns for the Corporate segment to increase order frequency and value.</li>
<li><strong>Inventory Management:</strong> Monitor sub-categories with negative profit trends and adjust stock levels accordingly.</li>
</ul></div>""", unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("<center><small>Novexa Technologies | Interactive Data Analytics Dashboard | Built with Streamlit</small></center>", unsafe_allow_html=True)
