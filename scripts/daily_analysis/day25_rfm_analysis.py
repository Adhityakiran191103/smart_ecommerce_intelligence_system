
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# DAY 25 - RFM CUSTOMER SEGMENTATION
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

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Convert InvoiceDate into datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

print("\nData cleaning completed!")

# ==========================================
# TASK 3: SET ANALYSIS DATE
# ==========================================

analysis_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("\nAnalysis Date:", analysis_date)

# ==========================================
# TASK 4: CALCULATE RFM METRICS
# ==========================================

rfm = df.groupby("CustomerID").agg(
    Recency=("InvoiceDate",
             lambda x: (analysis_date - x.max()).days),

    Frequency=("InvoiceNo", "nunique"),

    Monetary=("Revenue", "sum")
)

print("\nRFM CUSTOMER DATA:")
print(rfm.head(10))

# ==========================================
# TASK 5: ASSIGN RFM SCORES
# ==========================================

# Recency:
# Lower recency = better score

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

# Frequency:
# Higher frequency = better score

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# Monetary:
# Higher spending = better score

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

# ==========================================
# TASK 6: CALCULATE TOTAL RFM SCORE
# ==========================================

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

print("\nRFM SCORES:")
print(rfm.head(10))

# ==========================================
# TASK 7: CUSTOMER SEGMENTATION
# ==========================================

def customer_segment(row):

    if row["R_Score"] >= 4 and row["F_Score"] >= 4 and row["M_Score"] >= 4:
        return "Best Customers"

    elif row["R_Score"] >= 3 and row["F_Score"] >= 4:
        return "Loyal Customers"

    elif row["R_Score"] >= 4 and row["F_Score"] <= 2:
        return "New Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] <= 2:
        return "Lost Customers"

    else:
        return "Regular Customers"


rfm["Customer_Segment"] = rfm.apply(
    customer_segment,
    axis=1
)

print("\nCUSTOMER SEGMENTS:")
print(rfm[["RFM_Score", "Customer_Segment"]].head(20))

# ==========================================
# TASK 8: COUNT CUSTOMERS IN EACH SEGMENT
# ==========================================

segment_counts = rfm["Customer_Segment"].value_counts()

print("\nCUSTOMER SEGMENT DISTRIBUTION:")
print(segment_counts)

# ==========================================
# TASK 9: VISUALIZE CUSTOMER SEGMENTS
# ==========================================

plt.figure(figsize=(10, 6))

segment_counts.plot(kind="bar")

plt.title("Customer Segmentation using RFM Analysis")

plt.xlabel("Customer Segment")

plt.ylabel("Number of Customers")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig("day25_customer_segments.png")

plt.show()

# ==========================================
# TASK 10: VISUALIZE RFM METRICS
# ==========================================

plt.figure(figsize=(10, 6))

plt.scatter(
    rfm["Frequency"],
    rfm["Monetary"],
    alpha=0.5
)

plt.title("Customer Frequency vs Monetary Value")

plt.xlabel("Purchase Frequency")

plt.ylabel("Monetary Value")

plt.tight_layout()

plt.savefig("day25_frequency_monetary.png")

plt.show()

# ==========================================
# TASK 11: EXPORT RFM ANALYSIS
# ==========================================

rfm.to_csv("day25_rfm_customer_analysis.csv")

print("\nRFM analysis exported successfully!")

# ==========================================
# TASK 12: BUSINESS INSIGHTS
# ==========================================

print("\n========== BUSINESS INSIGHTS ==========")

print("Total Customers:", len(rfm))

print("\nBest Customers:",
      (rfm["Customer_Segment"] == "Best Customers").sum())

print("Loyal Customers:",
      (rfm["Customer_Segment"] == "Loyal Customers").sum())

print("At Risk Customers:",
      (rfm["Customer_Segment"] == "At Risk Customers").sum())

print("Lost Customers:",
      (rfm["Customer_Segment"] == "Lost Customers").sum())

print("\nMost Common Segment:", segment_counts.idxmax())

print("\nDAY 25 COMPLETED SUCCESSFULLY!")
