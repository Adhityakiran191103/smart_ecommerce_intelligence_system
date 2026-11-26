
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

downloads_folder = Path(r"F:\Downloads")
files = list(downloads_folder.rglob("Online Retail.xlsx"))

if not files:
    raise FileNotFoundError("Dataset not found!")

df = pd.read_excel(files[0])

print("Dataset loaded successfully")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

df = df.drop_duplicates()
df = df.dropna(subset=["CustomerID"])

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

total_revenue = df["TotalPrice"].sum()
print("\nTotal Revenue:", round(total_revenue, 2))

total_orders = df["InvoiceNo"].nunique()
print("Total Orders:", total_orders)

aov = total_revenue / total_orders
print("Average Order Value:", round(aov, 2))

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["TotalPrice"].sum().sort_index()

print("\nMonthly Revenue:")
print(monthly_sales.round(2))

best_month = monthly_sales.idxmax()
worst_month = monthly_sales.idxmin()

print("\nBest Month:", best_month)
print("Worst Month:", worst_month)

monthly_orders = df.groupby("Month")["InvoiceNo"].nunique()

print("\nMonthly Orders:")
print(monthly_orders)

monthly_growth = monthly_sales.pct_change() * 100

print("\nMonthly Revenue Growth:")
print(monthly_growth.round(2))

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="bar", title="Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o", title="Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 5))
monthly_orders.plot(kind="bar", title="Monthly Order Analysis")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print("\nDAY 19 COMPLETED!")
