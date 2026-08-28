# Novexa Technologies – Interactive Data Analytics Dashboard

## Project Overview

This project delivers a portfolio-ready **Interactive Data Analytics Dashboard** built with Python, Streamlit, Pandas, NumPy, Plotly, and Matplotlib. The dashboard provides real-time business intelligence, enabling stakeholders to explore sales performance, profitability, customer segments, and regional trends through dynamic filters and rich visualizations.

## Business Objective

The primary goal is to transform raw transactional data into actionable insights that drive strategic decision-making. Key objectives include:

- Identify top-performing and loss-making products/categories
- Track revenue and profit trends over time
- Analyze regional and segment-level performance
- Optimize discount strategies to protect profit margins
- Provide a self-service analytics platform for business users

## Dataset

A comprehensive synthetic retail sales dataset (`dataset.csv`) was generated to mirror real-world e-commerce/retail operations. It contains **10,000 transactions** across 4 years (2020–2023) with the following key attributes:

| Column | Description |
|--------|-------------|
| Order_ID | Unique order identifier |
| Order_Date | Date the order was placed |
| Ship_Date | Date the order was shipped |
| Customer_ID | Unique customer identifier |
| Segment | Customer segment (Consumer, Corporate, Home Office) |
| Region | Geographic region (East, West, Central, South) |
| Category | Product category (Furniture, Office Supplies, Technology) |
| Sub_Category | Product sub-category |
| Product_Name | Product name with variant details |
| Sales | Revenue generated per transaction |
| Quantity | Number of units sold |
| Discount | Discount percentage applied |
| Profit | Profit earned per transaction |

## Features

- **Interactive Sidebar Filters**: Date range, region, segment, and category filters
- **Dynamic KPI Cards**: Real-time updates based on applied filters
- **Plotly Visualizations**: Interactive charts with zoom, pan, and hover details
- **Business Insights**: Auto-generated key findings and recommendations
- **Responsive Layout**: Clean, professional, mobile-friendly design

## Dashboard Sections

1. **KPI Cards** – Total Revenue, Total Profit, Total Orders, Profit Margin, Avg Order Value
2. **Time-Based Trends** – Monthly sales and profit trend lines
3. **Category & Product Analysis** – Sales and profit by category, sub-category performance heatmap
4. **Regional & Segment Analysis** – Regional sales comparison, segment distribution donut chart, sales vs profit scatter plot
5. **Top & Underperformers** – Top 10 products by sales, top 10 loss-making products
6. **Discount Impact** – Analysis of how discount levels affect sales and profitability
7. **Business Insights & Recommendations** – Curated strategic takeaways

## KPIs Tracked

| KPI | Description |
|-----|-------------|
| 💰 Total Revenue | Sum of all sales transactions |
| 📈 Total Profit | Net profit across all orders |
| 🛒 Total Orders | Count of unique orders |
| 📊 Profit Margin | Overall profit as a percentage of sales |
| 💵 Avg Order Value | Average revenue per order |

## Technologies Used

- **Python** – Core programming language
- **Pandas** – Data manipulation and preprocessing
- **NumPy** – Numerical computations
- **Streamlit** – Web application framework
- **Plotly** – Interactive visualizations
- **Matplotlib** – Static chart rendering (where applicable)

## Project Structure

```
Novexa-Task-16-Interactive-Data-Analytics-Dashboard/
│
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── dataset/
│   └── dataset.csv                 # Sales transaction dataset
├── report/
│   └── Task_16_Dashboard_Report.pdf # Project analysis report
└── screenshots/
    ├── dashboard_overview.png       # Dashboard overview screenshot
    └── dashboard_analysis.png       # Analysis view screenshot
```

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/Novexa-Task-16-Interactive-Data-Analytics-Dashboard.git
cd Novexa-Task-16-Interactive-Data-Analytics-Dashboard

# Create a virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

## How to Run the Streamlit App

```bash
streamlit run app.py
```

The dashboard will open automatically in your default browser at `http://localhost:8501`.

## Dataset Source

The dataset (`dataset.csv`) is a comprehensive synthetic retail dataset generated to represent realistic e-commerce transactions. It includes diverse product categories, geographic regions, customer segments, and temporal patterns suitable for business analytics.

*Note: Since this is a synthetic dataset generated for educational and portfolio purposes, no external redistribution restrictions apply.*

## Key Business Insights

1. **Technology is the profit leader** – The Technology category outperforms others in both revenue and profit margins, suggesting strong market demand and pricing power.
2. **West region drives sales** – The West region consistently records the highest sales volume, indicating a mature market with high customer engagement.
3. **Consumer segment dominates** – While the Consumer segment contributes the largest share of revenue, the Corporate segment shows higher average order values, presenting an upselling opportunity.
4. **Discounts erode profitability** – High discount levels (30–40%) correlate with negative or minimal profits in certain categories, highlighting the need for a more strategic discount policy.
5. **Specific products drain profits** – Several Furniture and Office Supplies products consistently generate losses and should be reviewed for pricing, cost, or discontinuation.

## Screenshots

### Dashboard Overview
![Dashboard Overview](screenshots/dashboard_overview.png)

### Analysis View
![Analysis View](screenshots/dashboard_analysis.png)

## Author / Project Information

**Project**: Novexa Technologies – Task 16  
**Type**: Interactive Data Analytics Dashboard  
**Technologies**: Python, Pandas, NumPy, Streamlit, Plotly, Matplotlib  
**Status**: Production-ready, portfolio-ready  

---

*Built with precision and purpose.*
