"""
Generates a synthetic but realistic retail sales dataset for EDA practice.
Saves to retail_sales_data.csv in the same folder.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

N = 5000  # number of order line items

# --- Date range: 2 years of daily orders, with seasonality (holiday spikes) ---
start_date = pd.Timestamp("2023-01-01")
end_date = pd.Timestamp("2024-12-31")
all_days = pd.date_range(start_date, end_date, freq="D")

# Seasonal weight: higher sales in Nov-Dec (holidays) and July (summer sale)
def day_weight(d):
    month = d.month
    w = 1.0
    if month in (11, 12):
        w = 2.2
    elif month == 7:
        w = 1.5
    elif month in (1, 2):
        w = 0.8
    # weekend bump
    if d.dayofweek in (5, 6):
        w *= 1.3
    return w

weights = np.array([day_weight(d) for d in all_days])
weights = weights / weights.sum()
order_dates = rng.choice(all_days, size=N, p=weights)
order_dates = pd.to_datetime(order_dates)

# --- Product categories & products ---
categories = {
    "Electronics": ["Wireless Earbuds", "Smartphone", "Laptop", "Smartwatch", "Bluetooth Speaker"],
    "Clothing": ["Men's T-Shirt", "Women's Dress", "Denim Jeans", "Winter Jacket", "Sneakers"],
    "Home & Kitchen": ["Air Fryer", "Coffee Maker", "Blender", "Cookware Set", "Vacuum Cleaner"],
    "Beauty": ["Face Serum", "Perfume", "Hair Dryer", "Makeup Kit", "Sunscreen"],
    "Sports": ["Yoga Mat", "Dumbbell Set", "Running Shoes", "Cycling Helmet", "Football"],
    "Books": ["Fiction Novel", "Self-Help Book", "Cookbook", "Biography", "Children's Book"],
}
cat_list = list(categories.keys())
# category popularity weights (Electronics & Clothing sell more)
cat_weights = [0.24, 0.22, 0.16, 0.14, 0.14, 0.10]

base_prices = {
    "Wireless Earbuds": 45, "Smartphone": 480, "Laptop": 750, "Smartwatch": 150, "Bluetooth Speaker": 60,
    "Men's T-Shirt": 18, "Women's Dress": 42, "Denim Jeans": 55, "Winter Jacket": 90, "Sneakers": 65,
    "Air Fryer": 85, "Coffee Maker": 70, "Blender": 40, "Cookware Set": 120, "Vacuum Cleaner": 150,
    "Face Serum": 28, "Perfume": 55, "Hair Dryer": 35, "Makeup Kit": 48, "Sunscreen": 15,
    "Yoga Mat": 22, "Dumbbell Set": 65, "Running Shoes": 75, "Cycling Helmet": 40, "Football": 20,
    "Fiction Novel": 12, "Self-Help Book": 15, "Cookbook": 20, "Biography": 16, "Children's Book": 10,
}

product_category = rng.choice(cat_list, size=N, p=cat_weights)
product_name = [rng.choice(categories[c]) for c in product_category]
unit_price = np.array([base_prices[p] * rng.uniform(0.9, 1.1) for p in product_name]).round(2)
quantity = rng.integers(1, 6, size=N)

# small random discount
discount_pct = rng.choice([0, 0, 0, 5, 10, 15, 20], size=N) / 100
sales = (unit_price * quantity * (1 - discount_pct)).round(2)

# --- Customers ---
n_customers = 1200
customer_ids = rng.integers(10000, 10000 + n_customers, size=N)
customer_age = rng.integers(18, 70, size=N)
customer_gender = rng.choice(["Male", "Female", "Other"], size=N, p=[0.47, 0.50, 0.03])

regions = ["North", "South", "East", "West", "Central"]
region = rng.choice(regions, size=N, p=[0.22, 0.24, 0.20, 0.19, 0.15])

payment_methods = ["Credit Card", "Debit Card", "UPI", "Cash on Delivery", "Net Banking"]
payment = rng.choice(payment_methods, size=N, p=[0.30, 0.22, 0.28, 0.12, 0.08])

order_id = [f"ORD{100000 + i}" for i in range(N)]

df = pd.DataFrame({
    "OrderID": order_id,
    "OrderDate": order_dates,
    "CustomerID": customer_ids,
    "CustomerAge": customer_age,
    "CustomerGender": customer_gender,
    "Region": region,
    "ProductCategory": product_category,
    "ProductName": product_name,
    "Quantity": quantity,
    "UnitPrice": unit_price,
    "DiscountPct": (discount_pct * 100).astype(int),
    "Sales": sales,
    "PaymentMethod": payment,
})

# introduce a few missing values (realistic messiness)
missing_idx = rng.choice(df.index, size=40, replace=False)
df.loc[missing_idx, "CustomerAge"] = np.nan
missing_idx2 = rng.choice(df.index, size=25, replace=False)
df.loc[missing_idx2, "Region"] = np.nan

df = df.sort_values("OrderDate").reset_index(drop=True)
df.to_csv("retail_sales_data.csv", index=False)
print("Saved retail_sales_data.csv with shape:", df.shape)
print(df.head())
