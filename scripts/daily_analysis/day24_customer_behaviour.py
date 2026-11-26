
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# DAY 24 - CUSTOMER BEHAVIOUR ANALYSIS
# ==========================================

# TASK 1: LOAD DATASET

file_path = r"F:\downloads\online+retail (1)\Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())


# ==========================================
# TASK 2: DATA CLEANING
# ==========================================

# Remove missing Customer IDs
df = df.dropna(subset=["CustomerID"])

# Remove cancelled invoices
df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

# Remove invalid quantities and prices
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nData cleaning completed!")

print("\nCleaned Dataset:")
print(df.head())


# ==========================================
# TASK 3: CUSTOMER PURCHASE FREQUENCY
# ==========================================

purchase_frequency = (
    df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
    .sort_values(ascending=False)
)

print("\n================================")
print("TOP 10 CUSTOMERS BY PURCHASE FREQUENCY")
print("================================")

print(purchase_frequency.head(10))


# ==========================================
# TASK 4: CUSTOMER LIFETIME REVENUE
# ==========================================

customer_revenue = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n================================")
print("TOP 10 CUSTOMERS BY REVENUE")
print("================================")

print(customer_revenue.head(10))


# ==========================================
# TASK 5: AVERAGE ORDER VALUE (AOV)
# ==========================================

order_revenue = df.groupby("InvoiceNo")["Revenue"].sum()

average_order_value = order_revenue.mean()

print("\n================================")
print("AVERAGE ORDER VALUE")
print("================================")

print("Average Order Value:", round(average_order_value, 2))


# ==========================================
# TASK 6: CUSTOMER PERFORMANCE ANALYSIS
# ==========================================

customer_analysis = df.groupby("CustomerID").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Orders=("InvoiceNo", "nunique"),
    Total_Quantity=("Quantity", "sum")
)

# Calculate average order value per customer
customer_analysis["Average_Order_Value"] = (
    customer_analysis["Total_Revenue"] /
    customer_analysis["Total_Orders"]
)

# Sort by total revenue
customer_analysis = customer_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\n================================")
print("CUSTOMER PERFORMANCE ANALYSIS")
print("================================")

print(customer_analysis.head(10))


# ==========================================
# TASK 7: TOP 10 CUSTOMERS VISUALIZATION
# ==========================================

top_customers = customer_revenue.head(10)

plt.figure(figsize=(12, 6))

top_customers.plot(kind="bar")

plt.title("Top 10 Customers by Revenue")

plt.xlabel("Customer ID")

plt.ylabel("Total Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("day24_top_customers.png")

plt.show()


# ==========================================
# TASK 8: PURCHASE FREQUENCY VISUALIZATION
# ==========================================

top_frequency = purchase_frequency.head(10)

plt.figure(figsize=(12, 6))

top_frequency.plot(kind="bar")

plt.title("Top 10 Customers by Purchase Frequency")

plt.xlabel("Customer ID")

plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("day24_purchase_frequency.png")

plt.show()


# ==========================================
# TASK 9: BUSINESS INSIGHTS
# ==========================================

highest_revenue_customer = customer_revenue.idxmax()

highest_revenue = customer_revenue.max()

highest_frequency_customer = purchase_frequency.idxmax()

highest_orders = purchase_frequency.max()

print("\n================================")
print("BUSINESS INSIGHTS")
print("================================")

print("Highest Revenue Customer:", highest_revenue_customer)

print("Highest Customer Revenue:", round(highest_revenue, 2))

print("Most Frequent Customer:", highest_frequency_customer)

print("Highest Number of Orders:", highest_orders)

print("Average Order Value:", round(average_order_value, 2))


# ==========================================
# TASK 10: SAVE CUSTOMER ANALYSIS
# ==========================================

customer_analysis.to_csv(
    "day24_customer_analysis.csv"
)

print("\nCustomer analysis saved successfully!")

print("\nDAY 24 COMPLETED SUCCESSFULLY!")
