
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = r"F:\downloads\online+retail (1)\Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset loaded successfully!")
print(df.head())

print("\nDataset information:")
print(df.info())


# Remove missing customer IDs
df = df.dropna(subset=["CustomerID"])

# Remove cancelled transactions
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]

# Remove invalid quantities and prices
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("Cleaned dataset:")
print(df.head())


country_revenue = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTop 10 Countries by Revenue:")
print(country_revenue.head(10))


country_customers = (
    df.groupby("Country")["CustomerID"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nTop 10 Countries by Customers:")
print(country_customers.head(10))


country_analysis = df.groupby("Country").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Customers=("CustomerID", "nunique"),
    Total_Orders=("InvoiceNo", "nunique")
)

country_analysis["Revenue_Per_Customer"] = (
    country_analysis["Total_Revenue"] /
    country_analysis["Total_Customers"]
)

country_analysis = country_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCountry Performance:")
print(country_analysis.head(10))


top_countries = country_revenue.head(10)

plt.figure(figsize=(12, 6))

top_countries.plot(kind="bar")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("day23_country_revenue.png")
plt.show()
