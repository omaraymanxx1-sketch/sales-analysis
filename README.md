# Sales Analysis & Visualization

Project 1 — data visualization in Python (pandas and Matplotlib), with a Git/GitHub feature-branch workflow.

## 1. Restaurant sales: public dataset

Source: [seaborn tips dataset](https://github.com/mwaskom/seaborn-data/blob/master/tips.csv). The dataset contains 244 dining bills, tips, meal times, days and party sizes. Required fields were checked for missing values and invalid amounts; tip percentage is derived from bill and tip amounts. The sample does not provide dates, profit or a complete accounting period.

![Restaurant dashboard](charts/Restaurant_Sales_Dashboard.png)

See [restaurant results](RESTAURANT_RESULTS.md) for precise figures and limitations.

## 2. Retail sales: reproducible synthetic dataset

A complementary sample with 394 simulated retail orders, covering January–December 2025, four regions and three categories. These data are generated for demonstration and are not real company transactions.

![Retail dashboard](charts/Retail_Sales_Dashboard.png)

See [retail results](RESULTS.md) for revenue, profit, order count and leading products.

## Run locally in VS Code

Open the project folder and use Terminal → New Terminal:

```bash
python -m pip install -r requirements.txt
python restaurant_analysis.py
python sales_analysis.py
```

To regenerate the synthetic retail dataset: `python generate_data.py`.

## Project structure

```text
sales-analysis/
├── data/
│   ├── restaurant_bills.csv
│   └── retail_sales.csv
├── charts/
│   ├── Restaurant_Sales_Dashboard.png
│   └── Retail_Sales_Dashboard.png
├── restaurant_analysis.py
├── sales_analysis.py
├── generate_data.py
├── RESTAURANT_RESULTS.md
├── RESULTS.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Git workflow

The project was developed on `feature/sales-script`, committed and submitted through [Pull Request #1](https://github.com/omaraymanxx1-sketch/sales-analysis/pull/1). The GitHub integration published the commits. The local analysis scripts were executed and checked separately.
