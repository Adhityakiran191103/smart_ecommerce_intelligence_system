
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

downloads_folder = Path(r"F:\Downloads")
files = list(downloads_folder.rglob("Online Retail.xlsx"))

if not files:
    raise FileNotFoundError("Dataset not found!")

df = pd.read_excel(files[0])

print("Dataset loaded successfully")

df = df.drop_duplicates()
df = df.dropna(subset=["Description", "CustomerID"])

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

product_sales = df.groupby("Description").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("TotalPrice", "sum"),
    Total_Orders=("InvoiceNo", "nunique")
)

product_sales = product_sales.reset_index()

print("\nProduct Performance:")
print(product_sales.head(10))

top_quantity = product_sales.nlargest(
    10, "Total_Quantity"
)

print("\nTOP 10 BEST SELLING PRODUCTS")
print(top_quantity)

top_revenue = product_sales.nlargest(
    10, "Total_Revenue"
)

print("\nTOP 10 REVENUE GENERATING PRODUCTS")
print(top_revenue)

lowest_revenue = product_sales.nsmallest(
    10, "Total_Revenue"
)

print("\nLOWEST REVENUE GENERATING PRODUCTS")
print(lowest_revenue)

top_quantity.plot(
    x="Description",
    y="Total_Quantity",
    kind="bar",
    figsize=(12, 6),
    title="Top 10 Best Selling Products"
)

plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

top_revenue.plot(
    x="Description",
    y="Total_Revenue",
    kind="bar",
    figsize=(12, 6),
    title="Top 10 Revenue Generating Products"
)

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\nDAY 20 COMPLETED!")
