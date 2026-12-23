# E-Commerce Sales & Customer Churn Analysis

## Executive Summary
This portfolio project combines synthetic e-commerce transaction data, SQL analytics, and Python visualizations to understand revenue trends, returns, product profitability, and customer value. The output is a clean SQLite warehouse and Power BI/Tableau-ready CSV tables.

## Business Problem
An online retailer needs to identify profitable categories, detect return trends, and distinguish high-value customers from at-risk segments. This project answers:
- How much revenue is earned each month, and how do returns affect it?
- Which product categories generate the strongest profit margins?
- Which customers are recent, frequent, and valuable?

## Tech Stack
- Python: pandas and NumPy
- SQL: SQLite, CTEs, JOINs, NTILE, LAG, RANK
- Visualization: Matplotlib and Seaborn
- Database: SQLite
- BI-ready exports: CSV

## Key Findings
<!-- METRICS_START -->
- **Total revenue across completed orders:** $1,684,811.49.
- **Average monthly return rate:** 9.65%.
- **Top profitable category:** Fashion with $202,740.04 profit and 52.16% profit margin.
- **Largest RFM customer segment:** Hibernating (606 customers).
<!-- METRICS_END -->

## Visualizations

### Monthly Revenue vs Returns
![Monthly Revenue vs Returns](outputs/charts/monthly_revenue_returns.png)

### Profit Margin by Category
![Profit Margin by Category](outputs/charts/profit_margin_by_category.png)

### Customer RFM Segment Distribution
![Customer RFM Segment Distribution](outputs/charts/rfm_segment_distribution.png)

## Actionable Business Recommendations
- Prioritize marketing and inventory planning around the highest-profit categories.
- Investigate categories and periods with elevated return rates and improve product descriptions or quality checks.
- Retain Champions with loyalty benefits and high-value cross-sell campaigns.
- Re-engage At Risk and Hibernating customers with targeted win-back offers.
- Use the RFM segment exports to build recurring campaign audiences in Power BI or Tableau.

## Project Structure
```text
data/       Raw and cleaned datasets plus SQLite database
sql/        SQL analysis pipeline
src/        Data generation, SQL execution, and visualization scripts
outputs/    BI-ready CSVs and chart images
```

## How to Run
```powershell
& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt
& ".\.venv\Scripts\python.exe" src\generate_data.py
& ".\.venv\Scripts\python.exe" src\run_sql_pipeline.py
& ".\.venv\Scripts\python.exe" src\generate_charts.py
```

## Live Dashboard
```powershell
& ".\.venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

Open `http://127.0.0.1:8501` in a browser.
