import pandas as pd
from pathlib import Path

# Locate the Excel dataset
file_path = (
    Path(__file__).parent
    / "retail data science"
    / "Online Retail.xlsx"
)

# Load dataset
df = pd.read_excel(file_path)

# Convert invoice date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Remove transactions without customer IDs
df = df.dropna(subset=["CustomerID"])

# Exclude returns, cancellations and invalid prices
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (~df["InvoiceNo"].astype(str).str.startswith("C"))
].copy()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print(df.head())
print("Dataset shape:", df.shape)

reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("Reference date:", reference_date)

last_purchase = (
    df.groupby("CustomerID")["InvoiceDate"]
    .max()
)

recency = (reference_date - last_purchase).dt.days

print(recency.head())

frequency = (
    df.groupby("CustomerID")["InvoiceNo"]
    .nunique()
)

print(frequency.head())

monetary = (
    df.groupby("CustomerID")["Revenue"]
    .sum()
)

print(monetary.head())

rfm = pd.DataFrame({
    "Recency": recency,
    "Frequency": frequency,
    "Monetary": monetary
})

print("\nCustomer RFM Analysis:")
print(rfm.head(10))

print("\nRFM Dataset Shape:")
print(rfm.shape)

print("\nRFM Summary:")
print(rfm.describe())