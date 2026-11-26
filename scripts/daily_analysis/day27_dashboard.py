
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# DAY 27 - SMART E-COMMERCE INTELLIGENCE
# FINAL PROJECT DASHBOARD
# ==========================================

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Smart E-commerce Intelligence",
    page_icon="🛒",
    layout="wide"
)

# ==========================================
# CUSTOM DASHBOARD TITLE
# ==========================================

st.title("🛒 Smart E-commerce Intelligence System")

st.markdown(
    "An interactive business intelligence dashboard "
    "for sales, customers, RFM segmentation and churn analysis."
)

st.divider()

# ==========================================
# LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    file_path = r"F:\downloads\online+retail (1)\Online Retail.xlsx"

    df = pd.read_excel(file_path)

    # Remove missing customer IDs
    df = df.dropna(subset=["CustomerID"])

    # Remove cancelled invoices
    df = df[
        ~df["InvoiceNo"].astype(str).str.startswith("C")
    ]

    # Remove invalid transactions
    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    # Convert date
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"]
    )

    # Calculate revenue
    df["Revenue"] = (
        df["Quantity"] * df["UnitPrice"]
    )

    return df


try:

    df = load_data()

except Exception as e:

    st.error(f"Dataset loading failed: {e}")

    st.info(
        "Check your Excel file path and make sure "
        "the required libraries are installed."
    )

    st.stop()


# ==========================================
# SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

countries = sorted(df["Country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All Countries"] + countries
)

if selected_country == "All Countries":

    filtered_df = df.copy()

else:

    filtered_df = df[
        df["Country"] == selected_country
    ].copy()


# ==========================================
# GLOBAL METRICS
# ==========================================

analysis_date = (
    df["InvoiceDate"].max() +
    pd.Timedelta(days=1)
)

total_revenue = filtered_df["Revenue"].sum()

total_orders = filtered_df["InvoiceNo"].nunique()

total_customers = filtered_df["CustomerID"].nunique()

average_order_value = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)


# ==========================================
# CUSTOMER ANALYSIS
# ==========================================

customer_analysis = filtered_df.groupby(
    "CustomerID"
).agg(

    Last_Purchase=("InvoiceDate", "max"),

    Total_Revenue=("Revenue", "sum"),

    Total_Orders=("InvoiceNo", "nunique"),

    Total_Quantity=("Quantity", "sum")

)

customer_analysis["Inactive_Days"] = (
    analysis_date -
    customer_analysis["Last_Purchase"]
).dt.days


# ==========================================
# RFM ANALYSIS
# ==========================================

rfm = customer_analysis[
    ["Last_Purchase", "Total_Revenue", "Total_Orders"]
].copy()

rfm["Recency"] = (
    analysis_date - rfm["Last_Purchase"]
).dt.days

rfm["Frequency"] = rfm["Total_Orders"]

rfm["Monetary"] = rfm["Total_Revenue"]

# RFM scoring

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)


# Customer segments

def customer_segment(row):

    if (
        row["R_Score"] >= 4 and
        row["F_Score"] >= 4 and
        row["M_Score"] >= 4
    ):

        return "Best Customers"

    elif (
        row["R_Score"] >= 3 and
        row["F_Score"] >= 4
    ):

        return "Loyal Customers"

    elif (
        row["R_Score"] >= 4 and
        row["F_Score"] <= 2
    ):

        return "New Customers"

    elif (
        row["R_Score"] <= 2 and
        row["F_Score"] >= 3
    ):

        return "At Risk Customers"

    elif (
        row["R_Score"] <= 2 and
        row["F_Score"] <= 2
    ):

        return "Lost Customers"

    else:

        return "Regular Customers"


rfm["Customer_Segment"] = rfm.apply(
    customer_segment,
    axis=1
)


# ==========================================
# CHURN ANALYSIS
# ==========================================

def churn_status(days):

    if days <= 30:

        return "Active Customers"

    elif days <= 90:

        return "Potential Churn"

    elif days <= 180:

        return "High Churn Risk"

    else:

        return "Churned Customers"


customer_analysis["Customer_Status"] = (
    customer_analysis["Inactive_Days"]
    .apply(churn_status)
)

# ==========================================
# DASHBOARD SECTION 1: KPIs
# ==========================================

st.header("📊 Business Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"£{total_revenue:,.2f}"
)

col2.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "Total Customers",
    f"{total_customers:,}"
)

col4.metric(
    "Average Order Value",
    f"£{average_order_value:,.2f}"
)

st.caption(
    "Metrics reflect the selected country. "
    "Revenue is calculated from valid positive transactions."
)

st.divider()


# ==========================================
# DASHBOARD SECTION 2: SALES PERFORMANCE
# ==========================================

st.header("📈 Sales Performance")

monthly_sales = (
    filtered_df.groupby(
        filtered_df["InvoiceDate"].dt.to_period("M")
    )["Revenue"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = (
    monthly_sales["InvoiceDate"].astype(str)
)

fig_monthly = px.line(

    monthly_sales,

    x="Month",

    y="Revenue",

    markers=True,

    title="Monthly Revenue Trend",

    labels={
        "Revenue": "Revenue (£)",
        "Month": "Month"
    }

)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)


# ==========================================
# DASHBOARD SECTION 3: GEOGRAPHICAL ANALYSIS
# ==========================================

st.header("🌍 Geographical Sales Analysis")

if selected_country == "All Countries":

    country_sales = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_country = px.bar(

        country_sales,

        x="Country",

        y="Revenue",

        title="Top 10 Countries by Revenue",

        labels={"Revenue": "Revenue (£)"}

    )

    st.plotly_chart(
        fig_country,
        use_container_width=True
    )

else:

    st.info(
        f"Country selected: {selected_country}. "
        "Select All Countries to compare geographical performance."
    )


# ==========================================
# DASHBOARD SECTION 4: CUSTOMER INTELLIGENCE
# ==========================================

st.header("👥 Customer Intelligence")

col1, col2 = st.columns(2)

with col1:

    top_customers = (
        customer_analysis["Total_Revenue"]
        .nlargest(10)
        .reset_index()
    )

    fig_customers = px.bar(

        top_customers,

        x="CustomerID",

        y="Total_Revenue",

        title="Top 10 Customers by Revenue",

        labels={
            "Total_Revenue": "Revenue (£)"
        }

    )

    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )


with col2:

    frequency = (
        customer_analysis["Total_Orders"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    frequency.columns = [
        "Number_of_Orders",
        "Number_of_Customers"
    ]

    fig_frequency = px.histogram(

        customer_analysis,

        x="Total_Orders",

        nbins=20,

        title="Customer Purchase Frequency",

        labels={
            "Total_Orders": "Number of Orders"
        }

    )

    st.plotly_chart(
        fig_frequency,
        use_container_width=True
    )


# ==========================================
# DASHBOARD SECTION 5: RFM SEGMENTATION
# ==========================================

st.header("🎯 RFM Customer Segmentation")

segment_counts = (
    rfm["Customer_Segment"]
    .value_counts()
    .reset_index()
)

segment_counts.columns = [
    "Customer_Segment",
    "Number_of_Customers"
]

fig_rfm = px.pie(

    segment_counts,

    names="Customer_Segment",

    values="Number_of_Customers",

    title="Customer Segment Distribution",

    hole=0.4

)

st.plotly_chart(
    fig_rfm,
    use_container_width=True
)

st.subheader("RFM Customer Details")

st.dataframe(

    rfm[
        [
            "Recency",
            "Frequency",
            "Monetary",
            "R_Score",
            "F_Score",
            "M_Score",
            "Customer_Segment"
        ]
    ].sort_values(
        by="Monetary",
        ascending=False
    ),

    use_container_width=True

)


# ==========================================
# DASHBOARD SECTION 6: CHURN ANALYSIS
# ==========================================

st.header("⚠️ Customer Churn Intelligence")

status_counts = (
    customer_analysis["Customer_Status"]
    .value_counts()
    .reset_index()
)

status_counts.columns = [
    "Customer_Status",
    "Number_of_Customers"
]

col1, col2 = st.columns(2)

with col1:

    fig_churn = px.bar(

        status_counts,

        x="Customer_Status",

        y="Number_of_Customers",

        title="Customer Churn Distribution",

        labels={
            "Number_of_Customers": "Customers"
        }

    )

    st.plotly_chart(
        fig_churn,
        use_container_width=True
    )


with col2:

    churned_customers = (
        customer_analysis["Customer_Status"]
        == "Churned Customers"
    ).sum()

    churn_rate = (
        churned_customers /
        len(customer_analysis) * 100
        if len(customer_analysis) > 0 else 0
    )

    at_risk = customer_analysis[
        customer_analysis["Customer_Status"].isin(
            [
                "Potential Churn",
                "High Churn Risk",
                "Churned Customers"
            ]
        )
    ]

    revenue_at_risk = at_risk["Total_Revenue"].sum()

    st.metric(
        "Historical Inactivity-Based Churn Rate",
        f"{churn_rate:.2f}%"
    )

    st.metric(
        "Historical Revenue from At-Risk Customers",
        f"£{revenue_at_risk:,.2f}"
    )

    st.caption(
        "Churn is defined here as more than 180 days "
        "without a purchase. Revenue at risk represents "
        "historical customer revenue, not a forecast."
    )


# ==========================================
# DASHBOARD SECTION 7: BUSINESS INSIGHTS
# ==========================================

st.header("💡 Business Recommendations")

best_segment = (
    segment_counts.sort_values(
        by="Number_of_Customers",
        ascending=False
    ).iloc[0]["Customer_Segment"]
)

best_country = (
    df.groupby("Country")["Revenue"]
    .sum()
    .idxmax()
)

best_customer = (
    customer_analysis["Total_Revenue"]
    .idxmax()
)

st.success(
    f"The largest customer segment is {best_segment}."
)

if selected_country == "All Countries":

    st.info(
        f"{best_country} generates the highest revenue "
        "among all countries."
    )

st.info(
    f"Customer {best_customer:.0f} is the highest-revenue "
    "customer in the selected analysis."
)

if churn_rate > 0:

    st.warning(
        "Consider targeted retention campaigns for "
        "customers with long purchase inactivity."
    )

st.markdown(
    """
    **Recommended Business Actions**

    - Reward high-value and loyal customers.
    - Create targeted campaigns for inactive customers.
    - Investigate countries with lower sales performance.
    - Encourage repeat purchases through personalised offers.
    - Monitor monthly revenue trends.
    """
)


# ==========================================
# DASHBOARD SECTION 8: DOWNLOAD REPORT
# ==========================================

st.header("📥 Download Your Analysis")

csv_data = customer_analysis.merge(

    rfm[
        [
            "R_Score",
            "F_Score",
            "M_Score",
            "Customer_Segment"
        ]
    ],

    left_index=True,

    right_index=True,

    how="left"

)

csv_data["Customer_Status"] = (
    customer_analysis["Customer_Status"]
)

csv = csv_data.to_csv().encode("utf-8")

st.download_button(

    label="Download Customer Intelligence Report",

    data=csv,

    file_name="ecommerce_customer_intelligence.csv",

    mime="text/csv"

)

st.divider()

st.success(
    "Smart E-commerce Intelligence Dashboard "
    "is ready!"
)

st.caption(
    "Final Project | Python | Pandas | Streamlit | Plotly"
)
