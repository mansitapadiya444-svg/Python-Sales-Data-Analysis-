# Sales Data Analysis Using Python
# Beginner-friendly portfolio project
# Dataset is synthetic practice data generated for this project.

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
DATA_PATH = Path("data/sales_data.csv")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)
print("Original dataset shape:", df.shape)
print(df.head())

# 2. Inspect and clean the data
print("\nMissing values before cleaning:\n", df.isna().sum())
print("Duplicate order IDs before cleaning:", df["Order_ID"].duplicated().sum())

df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Region"] = df["Region"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df = df.drop_duplicates(subset="Order_ID", keep="first")
df = df.dropna(subset=["Order_Date", "Product", "Revenue_INR"])

# 3. Create useful date fields
df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# 4. Calculate summary KPIs
total_revenue = df["Revenue_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_revenue / total_orders if total_orders else 0

print("\n--- KEY PERFORMANCE INDICATORS ---")
print(f"Total revenue: ₹{total_revenue:,.2f}")
print(f"Unique orders: {total_orders:,}")
print(f"Units sold: {total_units:,.0f}")
print(f"Average revenue per order: ₹{average_order_value:,.2f}")

# 5. Business breakdowns
revenue_by_product = (
    df.groupby("Product", as_index=False)["Revenue_INR"].sum()
      .sort_values("Revenue_INR", ascending=False)
)
revenue_by_region = (
    df.groupby("Region", as_index=False)["Revenue_INR"].sum()
      .sort_values("Revenue_INR", ascending=False)
)
monthly_sales = (
    df.groupby("Year_Month", as_index=False)["Revenue_INR"].sum()
      .sort_values("Year_Month")
)

print("\nRevenue by product:\n", revenue_by_product.to_string(index=False))
print("\nRevenue by region:\n", revenue_by_region.to_string(index=False))
print("\nMonthly revenue:\n", monthly_sales.to_string(index=False))

# 6. Save clean data and summary tables
df.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
revenue_by_product.to_csv(OUTPUT_DIR / "revenue_by_product.csv", index=False)
revenue_by_region.to_csv(OUTPUT_DIR / "revenue_by_region.csv", index=False)
monthly_sales.to_csv(OUTPUT_DIR / "monthly_revenue.csv", index=False)

# 7. Visualize product revenue
plt.figure(figsize=(10, 6))
product_plot = revenue_by_product.sort_values("Revenue_INR")
plt.barh(product_plot["Product"], product_plot["Revenue_INR"])
plt.title("Total Revenue by Product")
plt.xlabel("Revenue (INR)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_by_product.png", dpi=150)
plt.show()

# 8. Visualize monthly revenue
plt.figure(figsize=(11, 5))
plt.plot(monthly_sales["Year_Month"], monthly_sales["Revenue_INR"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_revenue_trend.png", dpi=150)
plt.show()

# 9. Visualize regional revenue
plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region["Region"], revenue_by_region["Revenue_INR"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_by_region.png", dpi=150)
plt.show()

print(f"\nFinished. Cleaned data and charts are saved in: {OUTPUT_DIR.resolve()}")
