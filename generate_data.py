# Generates dummy sales data for the KPI dashboard (run once: python generate_data.py)
import random                      # random numbers for the dummy data
from datetime import date, timedelta
import pandas as pd                # to build the table and save it as CSV

random.seed(42)                    # fixed seed -> same data every time

REGIONS = ["North", "South", "East", "West"]
PRODUCTS = {                       # category -> list of (product, price)
    "Electronics": [("Headphones", 79.99), ("Smartwatch", 199.00), ("USB Cable", 9.99)],
    "Clothing":    [("T-Shirt", 19.99), ("Jeans", 59.90), ("Jacket", 129.00)],
    "Home":        [("Coffee Mug", 12.50), ("Lamp", 45.00), ("Pillow", 24.90)],
    "Sports":      [("Yoga Mat", 29.99), ("Dumbbells", 49.00), ("Water Bottle", 14.99)],
    "Books":       [("Novel", 14.00), ("Cookbook", 24.00), ("Notebook", 6.50)],
}

end_date = date(2026, 12, 8)       # last day of the data ("yesterday")
rows = []
for day in range(90):              # 90 days of history
    current = end_date - timedelta(days=89 - day)
    for _ in range(random.randint(10, 25)):          # 10-25 orders per day
        category = random.choice(list(PRODUCTS))
        product, price = random.choice(PRODUCTS[category])
        quantity = random.randint(1, 4)
        rows.append({
            "order_id": len(rows) + 1,
            "date": current.isoformat(),
            "region": random.choice(REGIONS),
            "category": category,
            "product": product,
            "quantity": quantity,
            "unit_price": price,
            "revenue": round(price * quantity, 2),
        })

pd.DataFrame(rows).to_csv("sales_data.csv", index=False)
print(f"Saved {len(rows)} orders to sales_data.csv")
