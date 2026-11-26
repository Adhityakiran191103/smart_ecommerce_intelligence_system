import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parent

file_path = Path(
    r"F:\downloads\online+retail (1)\Online Retail.xlsx"
)

if not file_path.exists():
    raise FileNotFoundError("Dataset not found!")

df = pd.read_excel(file_path)

print("Dataset loaded successfully!")
print(df.head())
print("Dataset shape:", df.shape)

df = df.dropna(
    subset=["Country", "Quantity", "UnitPrice", "InvoiceNo"]
)

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

print("\nData cleaning completed!")
print("Cleaned dataset shape:", df.shape)

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nRevenue calculated successfully!")

country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 COUNTRIES BY REVENUE")
print(country_revenue.head(10))

country_orders = (
    df.groupby("Country")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTOP 10 COUNTRIES BY ORDERS")
print(country_orders.head(10))

country_customers = (
    df.groupby("Country")["CustomerID"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTOP 10 COUNTRIES BY CUSTOMERS")
print(country_customers.head(10))

geo_analysis = df.groupby("Country").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Orders=("InvoiceNo", "nunique"),
    Total_Customers=("CustomerID", "nunique"),
    Total_Quantity=("Quantity", "sum")
)

geo_analysis = geo_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCOMPLETE GEOGRAPHICAL ANALYSIS")
print(geo_analysis.head(10))

top_country = country_revenue.idxmax()
top_revenue = country_revenue.max()

print("\nBEST PERFORMING COUNTRY")
print("Country:", top_country)
print("Total Revenue:", round(top_revenue, 2))

report_folder = project_folder / "reports"
figure_folder = report_folder / "figures"

report_folder.mkdir(parents=True, exist_ok=True)
figure_folder.mkdir(parents=True, exist_ok=True)

geo_analysis.to_csv(
    report_folder / "day21_geographical_analysis.csv"
)

country_revenue.to_csv(
    report_folder / "day21_country_revenue.csv"
)

country_orders.to_csv(
    report_folder / "day21_country_orders.csv"
)

country_customers.to_csv(
    report_folder / "day21_country_customers.csv"
)

print("\nReports saved successfully!")

top_10_revenue = country_revenue.head(10).sort_values()

plt.figure(figsize=(12, 7))
top_10_revenue.plot(kind="barh")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    figure_folder / "day21_top_10_countries.png",
    dpi=300
)

plt.show()

top_10_orders = country_orders.head(10).sort_values()

plt.figure(figsize=(12, 7))
top_10_orders.plot(kind="barh")

plt.title("Top 10 Countries by Orders")
plt.xlabel("Number of Orders")
plt.ylabel("Country")

plt.tight_layout()

plt.savefig(
    figure_folder / "day21_top_10_orders.png",
    dpi=300
)

plt.show()

print("\nTotal Countries:", df["Country"].nunique())
print("Total Revenue:", round(df["Revenue"].sum(), 2))
print("Top Revenue Country:", top_country)

print("\nDAY 21 COMPLETED SUCCESSFULLY!")