import pandas as pd

df = pd.read_csv("ecommerce_dummy_data.csv")

print(df.head())
print(df.info())
print(df.describe())

print(df.groupby("region")["sales_amount"].sum())

print(df.groupby("product_category")["sales_amount"].sum().sort_values(ascending=False).head(5))