
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

file_path = r"F:\downloads\online+retail (1)\Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset Loaded Successfully!")
print(df.head())

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df = df.dropna(subset=["Description", "CustomerID"])

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (~df["InvoiceNo"].astype(str).str.startswith("C"))
].copy()

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)

df["Day"] = df["InvoiceDate"].dt.day_name()

df["OrderValue"] = df.groupby("InvoiceNo")["Revenue"].transform("sum")

output_folder = Path("day22_outputs")
output_folder.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# TASK 1: MONTHLY REVENUE TREND

monthly_revenue = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(14, 6))

sns.lineplot(
    x=monthly_revenue.index,
    y=monthly_revenue.values,
    marker="o"
)

plt.title("Monthly Revenue Trend", fontsize=16)
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(output_folder / "monthly_revenue.png")
plt.show()


# TASK 2: TOP 10 PRODUCTS BY REVENUE

top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=top_products.values,
    y=top_products.index
)

plt.title("Top 10 Products by Revenue", fontsize=16)
plt.xlabel("Revenue")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(output_folder / "top_products.png")
plt.show()


# TASK 3: TOP 10 COUNTRIES BY REVENUE

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .nlargest(10)
    .sort_values()
)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=country_revenue.values,
    y=country_revenue.index
)

plt.title("Top 10 Countries by Revenue", fontsize=16)
plt.xlabel("Revenue")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(output_folder / "country_revenue.png")
plt.show()


# TASK 4: ORDER VALUE DISTRIBUTION

order_values = (
    df.groupby("InvoiceNo")["Revenue"]
    .sum()
)

plt.figure(figsize=(12, 6))

sns.histplot(
    order_values,
    bins=50,
    kde=True
)

plt.title("Order Value Distribution", fontsize=16)
plt.xlabel("Order Value")
plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig(output_folder / "order_distribution.png")
plt.show()


# TASK 5: REVENUE BY DAY OF WEEK

day_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

day_revenue = (
    df.groupby("Day")["Revenue"]
    .sum()
    .reindex(day_order)
)

plt.figure(figsize=(12, 6))

sns.barplot(
    x=day_revenue.index,
    y=day_revenue.values
)

plt.title("Revenue by Day of Week", fontsize=16)
plt.xlabel("Day")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig(output_folder / "day_revenue.png")
plt.show()


# FINAL SUMMARY

print("\n========== DAY 22 SUMMARY ==========")

print("Total Revenue:", round(df["Revenue"].sum(), 2))

print("Total Orders:", df["InvoiceNo"].nunique())

print("Top Performing Country:", country_revenue.idxmax())

print("Top Performing Product:", top_products.idxmax())

print("Highest Revenue Month:", monthly_revenue.idxmax())

print("\nAll visualizations saved successfully!")

print("Output Folder:", output_folder.resolve())
