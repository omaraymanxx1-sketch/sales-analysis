"""Generate reproducible synthetic sales transactions for a classroom demonstration."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

def main():
    rng = random.Random(42)
    products = {
        "Laptop": ("Electronics", 750, .18),
        "Headphones": ("Electronics", 65, .32),
        "Monitor": ("Electronics", 180, .23),
        "Desk": ("Furniture", 240, .25),
        "Chair": ("Furniture", 120, .30),
        "Bookshelf": ("Furniture", 95, .27),
        "Notebook": ("Stationery", 6, .44),
        "Pen set": ("Stationery", 12, .43),
        "Planner": ("Stationery", 18, .38),
    }
    regions = ["North", "South", "East", "West"]
    rows = []
    for month in range(1, 13):
        count = 24 + month + (14 if month in (11, 12) else 0)
        for _ in range(count):
            product = rng.choice(list(products))
            category, unit_price, margin = products[product]
            quantity = rng.randint(1, 5) if category != "Stationery" else rng.randint(2, 18)
            discount = rng.choice([0, 0, 0, .05, .10, .15])
            revenue = round(quantity * unit_price * (1 - discount), 2)
            cost = round(quantity * unit_price * (1 - margin), 2)
            rows.append([f"S{len(rows)+1:04}", date(2025,month,1)+timedelta(days=rng.randrange(28)), rng.choices(regions,[32,23,25,20])[0], category, product, quantity, unit_price, discount, revenue, round(revenue-cost,2)])
    with (Path(__file__).parent / "data" / "retail_sales.csv").open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["OrderID","Date","Region","Category","Product","Quantity","UnitPriceUSD","Discount","RevenueUSD","ProfitUSD"])
        writer.writerows(rows)

if __name__ == "__main__":
    main()
