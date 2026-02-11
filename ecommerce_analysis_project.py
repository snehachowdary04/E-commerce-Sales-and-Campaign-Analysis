
# E-Commerce Sales & Marketing Analysis Project
# MOVATE Data Analyst Internship - End-to-End Example

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Load dataset
df = pd.read_csv("ecommerce_dummy_data.csv")

# -----------------------------
# Step 1: Data Cleaning
# -----------------------------
print("Data Info:")
print(df.info())

# Convert order_date to datetime
df['order_date'] = pd.to_datetime(df['order_date'])

# Check missing values
print("Missing values:")
print(df.isnull().sum())

# -----------------------------
# Step 2: SQL-like Analysis using Pandas
# -----------------------------

# Total sales by region
sales_by_region = df.groupby('region')['sales_amount'].sum().reset_index()
print("\nTotal Sales by Region:")
print(sales_by_region)

# Top 5 products by revenue
top_products = df.groupby('product_category')['sales_amount'].sum().reset_index().sort_values(by='sales_amount', ascending=False).head(5)
print("\nTop 5 Products by Revenue:")
print(top_products)

# Monthly sales trend
monthly_sales = df.groupby(df['order_date'].dt.to_period('M'))['sales_amount'].sum().reset_index()
monthly_sales['order_date'] = monthly_sales['order_date'].astype(str)
print("\nMonthly Sales Trend:")
print(monthly_sales)

# Average discount per product category
avg_discount = df.groupby('product_category')['discount'].mean().reset_index()
print("\nAverage Discount by Product Category:")
print(avg_discount)

# -----------------------------
# Step 3: Visualization
# -----------------------------

plt.figure(figsize=(8,5))
sns.barplot(x='region', y='sales_amount', data=sales_by_region)
plt.title("Total Sales by Region")
plt.savefig("sales_by_region.png")
plt.show()

plt.figure(figsize=(8,5))
sns.lineplot(x='order_date', y='sales_amount', data=monthly_sales)
plt.title("Monthly Sales Trend")
plt.xticks(rotation=45)
plt.savefig("monthly_sales_trend.png")
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(x='product_category', y='sales_amount', data=top_products)
plt.title("Top 5 Product Categories by Revenue")
plt.savefig("top_products.png")
plt.show()

# -----------------------------
# Step 4: A/B Testing
# -----------------------------

group_A = df[df['group'] == 'A']['conversion']
group_B = df[df['group'] == 'B']['conversion']

conv_A = group_A.mean()
conv_B = group_B.mean()

print(f"Conversion Rate Group A: {conv_A:.2f}")
print(f"Conversion Rate Group B: {conv_B:.2f}")

# T-test for significance
t_stat, p_value = stats.ttest_ind(group_A, group_B)
print(f"T-test results: t-stat={t_stat:.4f}, p-value={p_value:.4f}")

if p_value < 0.05:
    print("Result: The new campaign (Group B) performed significantly better!")
else:
    print("Result: No significant difference between campaigns.")

# -----------------------------
# End of Project
# -----------------------------
