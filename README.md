# Smart E-commerce Intelligence System

An end-to-end retail analytics project developed over 27 days, transforming real-world e-commerce transaction data into actionable business insights through Python, Pandas, customer analytics, data visualization, and an interactive Streamlit dashboard.

The project demonstrates a complete analytical workflow, from Python fundamentals and data preparation to customer segmentation, churn analysis, and business intelligence.

---

## Project Overview

The Smart E-commerce Intelligence System analyses retail transaction data to understand sales performance, product trends, customer purchasing behaviour, and customer retention.

### Key Features

- Data cleaning and validation
- Exploratory Data Analysis (EDA)
- Sales and revenue analysis
- Product performance analysis
- Geographical revenue analysis
- Customer purchasing behaviour
- Customer lifetime spending analysis
- RFM (Recency, Frequency, Monetary) analysis
- Customer segmentation
- Inactivity-based churn classification
- Revenue-at-risk analysis
- Interactive Streamlit dashboard
- Business insights and recommendations

---

## Project Highlights

| Component | Implementation |
|---|---|
| Development duration | 27 days |
| Programming language | Python |
| Data analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Dashboard | Streamlit |
| Customer analytics | RFM analysis |
| Segmentation | Rule-based customer segments |
| Churn analysis | Inactivity-based classification |
| Version control | Git and GitHub |

---

## Project Development Journey

The project was developed progressively across seven phases.

| Phase | Days | Focus |
|---|---|---|
| Phase 1 | 1–7 | Python fundamentals |
| Phase 2 | 8–14 | Pandas and data handling |
| Phase 3 | 15–17 | Retail analytics and RFM fundamentals |
| Phase 4 | 18–20 | Customer, sales and product intelligence |
| Phase 5 | 21–23 | Geographical analysis and visualization |
| Phase 6 | 24–25 | Customer behaviour and segmentation |
| Phase 7 | 26–27 | Churn analysis and interactive dashboard |

### Major Analytical Milestones

**Customer Intelligence**

- Customer-level revenue analysis
- Purchase frequency analysis
- Average Order Value (AOV)
- Identification of high-value customers

**RFM Customer Segmentation**

- Recency: How recently a customer purchased
- Frequency: How often a customer purchased
- Monetary: How much a customer spent
- Customer scoring and segment classification

**Customer Churn Analysis**

- Classification based on customer inactivity
- Identification of active, potential churn, high-risk and churned customers
- Historical revenue associated with inactive customers

**Interactive Dashboard**

- Key business performance indicators
- Monthly revenue trends
- Geographical performance
- Customer intelligence
- RFM segmentation
- Churn analysis
- Business recommendations
- Downloadable customer analysis

---

## Dashboard Preview

The final application is built using Streamlit and Plotly.

To launch the dashboard:

```bash
streamlit run app/day27_dashboard.py
```

Add dashboard screenshots to `reports/figures/` as you prepare the final presentation of the project.

---

## Visualizations

The repository includes the following analytical visualizations:

| Day | Visualization |
|---|---|
| 23 | Country-wise revenue |
| 24 | Customer purchase frequency |
| 24 | Top customers |
| 25 | Customer segments |
| 25 | Frequency vs. monetary analysis |
| 26 | Customer churn classification |
| 26 | Revenue at risk |

All visualizations are available in `reports/figures/`.

---

## Dataset

This project uses the **Online Retail** transaction dataset.

Expected local dataset location:

```text
data/raw/Online Retail.xlsx
```

Typical dataset columns include:

- InvoiceNo
- StockCode
- Description
- Quantity
- InvoiceDate
- UnitPrice
- CustomerID
- Country

**Data privacy:** The original dataset and customer-level exports should remain local and must not be committed publicly. The repository excludes private data files.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Dashboard | Streamlit |
| Development | VS Code, Jupyter Notebook |
| Data Processing | Excel, CSV |
| Version Control | Git, GitHub |
| Analytics | EDA, RFM, Customer Segmentation |

---

## Repository Structure

```text
smart_ecommerce_intelligence_system/
│
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── .env.example
│
├── app/
│   └── day27_dashboard.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── README.md
│
├── notebooks/
│   └── README.md
│
├── scripts/
│   ├── daily_analysis/
│   │   └── Day 16–27 analysis scripts
│   └── run_pipeline.py
│
├── reports/
│   ├── figures/
│   │   └── Day 23–26 visualizations
│   └── README.md
│
├── src/
│   └── ecommerce_intelligence/
│
├── tests/
│   ├── README.md
│   └── test_smoke.py
│
└── docs/
    ├── PROJECT_ROADMAP.md
    └── DATA_DICTIONARY.md
```

---

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Adhityakiran191103/smart_ecommerce_intelligence_system.git
```

### 2. Navigate into the project

```bash
cd smart_ecommerce_intelligence_system
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Add the dataset

Place the Excel dataset in:

```text
data/raw/Online Retail.xlsx
```

### 7. Run the dashboard

```bash
streamlit run app/day27_dashboard.py
```

The dashboard's dataset path must be configured to match the local dataset location.

---

## Analytical Methodology and Limitations

- RFM scores are calculated using customer transaction history.
- Customer segments are assigned using rule-based scoring and classification.
- Churn categories are based on defined inactivity thresholds.
- Revenue at risk represents historical revenue associated with inactive customers; it is not a guaranteed future revenue loss.
- The project is an analytics and business intelligence implementation, not a validated predictive churn model.

These distinctions help ensure that the analytical findings are interpreted correctly.

---

## Learning Outcomes

Through this 27-day project, I developed practical experience in:

- Python programming and problem-solving
- Data manipulation using Pandas
- Working with real-world retail datasets
- Exploratory data analysis
- Sales and product performance analysis
- Customer purchasing behaviour
- RFM scoring and segmentation
- Customer churn analysis
- Data visualization
- Interactive dashboard development
- Translating data into business recommendations
- Git and GitHub project management

---

## Final Project Status

**Development milestone: Day 27 / 27 — Completed**

The project brings together foundational programming, retail data analysis, customer intelligence, visualization, and an interactive dashboard in one structured application.

---

*Building practical data science skills through consistent learning, implementation, experimentation, and business-focused problem-solving.*
