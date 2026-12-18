# Sales Analysis

A small retail sales analysis project for Project 1, demonstrating data visualization with Python (pandas and Matplotlib) and a Git/GitHub feature-branch workflow.

## Dataset
The CSV contains synthetic, reproducible retail orders from January to December 2025, across four regions and three categories. Each row is one order. All amounts are in USD. It is not real company data.

## Run in VS Code
Open the project folder, then open a new terminal:

```bash
python -m pip install -r requirements.txt
python sales_analysis.py
```

To regenerate the sample data: `python generate_data.py`.

## Dashboard
![Sales dashboard](Sales_Dashboard.png)

The dashboard shows total revenue, profit, order count, margin, monthly revenue, sales by category and region, and the five most profitable products. See RESULTS.md for the precise totals and findings.

## Dataset columns
OrderID, Date, Region, Category, Product, Quantity, UnitPriceUSD, Discount (fraction), RevenueUSD (after discount), ProfitUSD (revenue minus estimated cost).
