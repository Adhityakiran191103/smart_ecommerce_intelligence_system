
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# DAY 26 - CUSTOMER CHURN ANALYSIS
# ==========================================

# TASK 1: LOAD DATASET

file_path = r"F:\downloads\online+retail (1)\Online Retail.xlsx"

df = pd.read_excel(file_path)

print("Dataset loaded successfully!")

# ==========================================
# TASK 2: DATA CLEANING
# ==========================================

df = df.dropna(subset=["CustomerID"])

df = df[
    ~df["InvoiceNo"].astype(str).str.startswith("C")
]

df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nData cleaning completed!")

# ==========================================
# TASK 3: SET ANALYSIS DATE
# ==========================================

analysis_date = (
    df["InvoiceDate"].max() + pd.Timedelta(days=1)
)

print("\nAnalysis Date:", analysis_date)

# ==========================================
# TASK 4: CUSTOMER LAST PURCHASE
# ==========================================

customer_last_purchase = df.groupby("CustomerID").agg(
    Last_Purchase=("InvoiceDate", "max"),

    Total_Revenue=("Revenue", "sum"),

    Total_Orders=("InvoiceNo", "nunique")
)

print("\nCustomer Last Purchase:")
print(customer_last_purchase.head())

# ==========================================
# TASK 5: CALCULATE INACTIVE DAYS
# ==========================================

customer_last_purchase["Inactive_Days"] = (
    analysis_date -
    customer_last_purchase["Last_Purchase"]
).dt.days

print("\nCustomer Inactivity:")
print(
    customer_last_purchase[
        ["Inactive_Days", "Total_Revenue"]
    ].head(10)
)

# ==========================================
# TASK 6: IDENTIFY CHURN RISK
# ==========================================

def identify_churn(days):

    if days <= 30:
        return "Active Customers"

    elif days <= 90:
        return "Potential Churn"

    elif days <= 180:
        return "High Churn Risk"

    else:
        return "Churned Customers"


customer_last_purchase["Customer_Status"] = (
    customer_last_purchase["Inactive_Days"]
    .apply(identify_churn)
)

print("\nCustomer Status:")
print(
    customer_last_purchase[
        ["Inactive_Days", "Customer_Status"]
    ].head(20)
)

# ==========================================
# TASK 7: CUSTOMER STATUS DISTRIBUTION
# ==========================================

status_counts = (
    customer_last_purchase["Customer_Status"]
    .value_counts()
)

print("\nCustomer Status Distribution:")
print(status_counts)

# ==========================================
# TASK 8: CALCULATE CHURN RATE
# ==========================================

total_customers = len(customer_last_purchase)

churned_customers = (
    customer_last_purchase["Customer_Status"]
    == "Churned Customers"
).sum()

churn_rate = (
    churned_customers / total_customers
) * 100

print("\nTotal Customers:", total_customers)

print("Churned Customers:", churned_customers)

print("Churn Rate:", round(churn_rate, 2), "%")

# ==========================================
# TASK 9: REVENUE AT RISK
# ==========================================

at_risk_customers = customer_last_purchase[
    customer_last_purchase["Customer_Status"].isin(
        ["Potential Churn", "High Churn Risk", "Churned Customers"]
    )
]

revenue_at_risk = at_risk_customers["Total_Revenue"].sum()

print("\nRevenue at Risk:", round(revenue_at_risk, 2))

# ==========================================
# TASK 10: CUSTOMER STATUS VISUALIZATION
# ==========================================

plt.figure(figsize=(10, 6))

status_counts.plot(kind="bar")

plt.title("Customer Churn and Retention Analysis")

plt.xlabel("Customer Status")

plt.ylabel("Number of Customers")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("day26_customer_churn.png")

plt.show()

# ==========================================
# TASK 11: REVENUE AT RISK VISUALIZATION
# ==========================================

plt.figure(figsize=(10, 6))

at_risk_customers.groupby(
    "Customer_Status"
)["Total_Revenue"].sum().plot(kind="bar")

plt.title("Revenue at Risk by Customer Status")

plt.xlabel("Customer Status")

plt.ylabel("Revenue")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("day26_revenue_at_risk.png")

plt.show()

# ==========================================
# TASK 12: EXPORT CUSTOMER CHURN DATA
# ==========================================

customer_last_purchase.to_csv(
    "day26_customer_churn_analysis.csv"
)

print("\nCustomer churn analysis exported successfully!")

# ==========================================
# TASK 13: BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print("Total Customers:", total_customers)

print("Active Customers:",
      (customer_last_purchase["Customer_Status"]
       == "Active Customers").sum())

print("Potential Churn:",
      (customer_last_purchase["Customer_Status"]
       == "Potential Churn").sum())

print("High Churn Risk:",
      (customer_last_purchase["Customer_Status"]
       == "High Churn Risk").sum())

print("Churned Customers:", churned_customers)

print("Churn Rate:", round(churn_rate, 2), "%")

print("Revenue at Risk:", round(revenue_at_risk, 2))

print("\nDAY 26 COMPLETED SUCCESSFULLY!")
