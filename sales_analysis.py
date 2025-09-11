# sales_analysis.py
# Sales Dashboard: Data Analysis & Visualization
# Requirements: pandas, numpy, matplotlib
# Usage: python sales_analysis.py

import os
from datetime import datetime
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Config
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales_data.csv")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1) Load & parse
df = pd.read_csv(DATA_PATH)
df['Date'] = pd.to_datetime(df['Date'])
df['YearMonth'] = df['Date'].dt.to_period('M').astype(str)

# 2) KPIs
kpis = {
    "total_sales": float(df['Sales'].sum()),
    "total_profit": float(df['Profit'].sum()),
    "avg_order_value": float(df.groupby('Order_ID')['Sales'].sum().mean()),
    "orders": int(df['Order_ID'].nunique()),
    "customers": int(df['Customer'].nunique())
}
pd.Series(kpis).to_json(os.path.join(OUTPUT_DIR, "kpis.json"), indent=2)

# 3) Aggregations
monthly = df.groupby('YearMonth', as_index=False).agg(Sales=('Sales','sum'), Profit=('Profit','sum'))
region_sales = df.groupby('Region', as_index=False)['Sales'].sum().sort_values('Sales', ascending=False)
category_sales = df.groupby(['Category'], as_index=False)['Sales'].sum().sort_values('Sales', ascending=False)
top_products = df.groupby('Product', as_index=False)['Sales'].sum().sort_values('Sales', ascending=False).head(10)
top_customers = df.groupby('Customer', as_index=False)['Sales'].sum().sort_values('Sales', ascending=False).head(10)

# Save tables
monthly.to_csv(os.path.join(OUTPUT_DIR, "monthly_sales.csv"), index=False)
region_sales.to_csv(os.path.join(OUTPUT_DIR, "region_sales.csv"), index=False)
category_sales.to_csv(os.path.join(OUTPUT_DIR, "category_sales.csv"), index=False)
top_products.to_csv(os.path.join(OUTPUT_DIR, "top_products.csv"), index=False)
top_customers.to_csv(os.path.join(OUTPUT_DIR, "top_customers.csv"), index=False)

# 4) Charts (matplotlib)
plt.figure()
plt.plot(monthly['YearMonth'], monthly['Sales'], marker='o')
plt.xticks(rotation=45, ha='right')
plt.title("Monthly Sales Trend")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "monthly_sales_trend.png"))
plt.close()

plt.figure()
plt.bar(region_sales['Region'], region_sales['Sales'])
plt.title("Sales by Region")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "sales_by_region.png"))
plt.close()

plt.figure()
plt.bar(category_sales['Category'], category_sales['Sales'])
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "sales_by_category.png"))
plt.close()

plt.figure()
plt.barh(top_products['Product'], top_products['Sales'])
plt.title("Top 10 Products by Sales")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_products.png"))
plt.close()

plt.figure()
plt.barh(top_customers['Customer'], top_customers['Sales'])
plt.title("Top 10 Customers by Sales")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "top_customers.png"))
plt.close()

print("Analysis complete. Outputs saved to:", OUTPUT_DIR)
