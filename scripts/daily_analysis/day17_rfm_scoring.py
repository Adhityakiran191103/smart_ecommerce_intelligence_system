
import pandas as pd

# Import RFM data from Day 16
from day16_rfm_analysis import rfm

print("RFM dataset loaded successfully!")

print(rfm.head())
print(rfm.info())


# Recency scoring: lower is better

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
)

# Frequency scoring: higher is better

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
)

# Monetary scoring: higher is better

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
)

print("\nRFM SCORES:")
print(rfm.head(10))


rfm["RFM_Total"] = (
    rfm["R_Score"].astype(int) +
    rfm["F_Score"].astype(int) +
    rfm["M_Score"].astype(int)
)

print("\nTOP 10 CUSTOMERS:")

print(
    rfm.sort_values(
        "RFM_Total",
        ascending=False
    ).head(10)
)

def customer_segment(row):

    r = int(row["R_Score"])
    f = int(row["F_Score"])
    m = int(row["M_Score"])

    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"

    elif f >= 4:
        return "Loyal Customers"

    elif m >= 4:
        return "Big Spenders"

    elif r <= 2 and f >= 3:
        return "At Risk"

    elif r <= 2 and f <= 2:
        return "Lost Customers"

    else:
        return "Regular Customers"


rfm["Segment"] = rfm.apply(
    customer_segment,
    axis=1
)

print("\nCUSTOMER SEGMENTS:")
print(rfm["Segment"].value_counts())


rfm.to_csv("day17_rfm_results.csv")

print("\nDay 17 completed successfully!")
print("RFM results saved!")
