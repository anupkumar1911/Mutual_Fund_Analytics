# Mutual Fund Analytics

## Project Overview

Mutual Fund Analytics is an end-to-end data analytics project developed as part of the Bluestock Fintech internship.

The project analyses mutual fund NAV history, scheme performance, fund-house assets under management (AUM), investor transactions, portfolio holdings, benchmark indices, SIP inflows and industry-level trends.

It uses Python, SQL, SQLite, statistical analysis and interactive visualisation to transform raw financial datasets into meaningful analytical insights.

## Project Objectives

- Extract, clean and validate mutual fund datasets.
- Design relational and dimensional database structures.
- Analyse historical NAV and mutual fund performance.
- Calculate CAGR, Sharpe ratio, Sortino ratio, alpha, beta and maximum drawdown.
- Examine fund categories and Direct versus Regular plans.
- Analyse AUM distribution across fund houses.
- Study investor transaction behaviour and SIP patterns.
- Evaluate portfolio concentration and downside risk.
- Develop an interactive mutual fund analytics dashboard.
- Present findings through reports, notebooks and visualisations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analytics |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Static visualisation |
| Seaborn | Statistical visualisation |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| SQLite | Analytical database |
| SQL | Data querying |
| SQLAlchemy | Database operations |
| SciPy | Statistical calculations |
| Requests | API data extraction |
| Jupyter Notebook | Exploratory and advanced analysis |
| Git and GitHub | Version control |

## Dataset Overview

The project includes 10 primary datasets:

1. Fund Master
2. NAV History
3. Scheme Performance
4. Portfolio Holdings
5. AUM by Fund House
6. Category Inflows
7. Monthly SIP Inflows
8. Investor Transactions
9. Benchmark Indices
10. Industry Folio Count

Additional historical NAV data was retrieved through the MFAPI API for six mutual fund schemes.

### Database and Dataset Summary

| Metric | Value |
|---|---:|
| Mutual fund schemes | 40 |
| Fund houses represented | 10 |
| Investor transaction records | 32,778 |
| Historical NAV records | 46,000 |
| Portfolio holding records | 322 |
| Benchmark index records | 8,050 |
| AUM records | 90 |
| Category inflow records | 144 |
| Monthly SIP records | 48 |
| Industry folio records | 21 |

The datasets cover different reporting periods and are not a complete representation of the Indian mutual fund industry. All findings should be interpreted within the scope of the available data.

## Database Design

Two database implementations were developed during the project.

### 1. PostgreSQL relational database

The initial database design contained 10 relational tables and 87,533 records.

It supported structured data storage, relational analysis and SQL-based querying.

### 2. SQLite analytical database

A subsequent analytical database was developed using a dimensional star-schema design.

| Table | Records |
|---|---:|
| dim_fund | 40 |
| dim_date | 1,297 |
| fact_nav | 46,000 |
| fact_aum | 90 |
| fact_transactions | 32,778 |
| fact_performance | 40 |
| **Total** | **80,245** |

Database validation included primary-key checks, foreign-key integrity and record-count verification.

The SQLite database is available locally as `bluestock_mf.db`. Database files are excluded from Git tracking.

### SQL Query Validation

Ten analytical SQL queries were executed and validated successfully.

The queries cover:

- Latest NAV by scheme.
- Average NAV by scheme.
- Transaction-type distribution.
- Monthly SIP inflows.
- Fund-wise transaction amounts.
- KYC status analysis.
- Scheme performance and benchmark comparison.
- Category-wise expense ratios.
- Fund-house AUM trends.
- State-wise investor transaction analysis.

**Validation result: 10 out of 10 queries passed.**

## Project Analysis

### 1. Exploratory Data Analysis

The EDA phase examined:

- Fund performance and category-wise returns.
- Historical NAV movements.
- AUM distribution by fund house.
- Investor transaction behaviour.
- SIP and category inflows.
- Investor age and geographic distribution.
- Portfolio holdings and sector exposure.
- Benchmark index movements.

Notebook: `notebooks/EDA_Analysis.ipynb`

### 2. Fund Performance Analytics

The performance analysis evaluates 40 mutual fund schemes using:

- Three-year CAGR.
- Sharpe ratio.
- Sortino ratio.
- Alpha and beta.
- Maximum drawdown.
- Composite fund scoring and ranking.
- Benchmark comparison.

Main deliverables:

- `Performance_Analytics.ipynb`
- `fund_scorecard.csv`
- `alpha_beta.csv`
- `benchmark_comparison.png`

### 3. Advanced Analytics

The advanced analytics phase includes:

- Historical Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Investor cohort analysis.
- SIP continuity analysis.
- Portfolio sector concentration using the Herfindahl-Hirschman Index (HHI).
- Rolling risk-adjusted performance analysis.

Notebook: `notebooks/Advanced_Analytics.ipynb`

Outputs are available in `reports/advanced_analytics/`.

### 4. Fund Recommendation Analysis

A risk-based fund recommendation script was developed to rank schemes using risk category, Sharpe ratio and expense ratio.

Script: `recommender.py`

The recommendations are analytical outputs based on historical dataset values and are not investment advice.

## Interactive Dashboard

An interactive four-page dashboard was developed using Streamlit and Plotly.

### Dashboard Pages

**1. Industry Overview**
- AUM overview.
- Monthly SIP inflows.
- Industry folio trends.
- Fund-house AUM comparison.

**2. Fund Performance**
- Fund scorecard.
- Risk-return analysis.
- NAV and benchmark comparison.
- Fund-house, category and plan filters.

**3. Investor Analytics**
- Transaction distribution.
- Investor age-group analysis.
- Geographic transaction trends.
- Investor analytics KPIs.

**4. SIP and Market Trends**
- SIP inflow trends.
- NIFTY 50 comparison.
- Category inflow heatmap.
- Category-wise net inflows.

Dashboard source: `dashboard/app.py`

Exported dashboard reports:

- `reports/dashboard_exports/mutual_fund_dashboard_report.pdf`
- Four individual dashboard PNG exports.

### Run the Dashboard

From the project root, activate the virtual environment and run:

```bash
streamlit run dashboard/app.py
```

The application will normally open at:

`http://localhost:8501`

The dashboard loads its input datasets from `data/processed/` and the fund scorecard from the project root.

## Data Validation and Quality Assurance

Data quality checks were performed using Python and Pandas.

Validation included:

- Missing-value detection.
- Duplicate-record checks.
- Data-type and date validation.
- Primary-key and unique identifier checks.
- AMFI scheme-code consistency.
- Numerical and financial-value checks.
- Referential integrity.
- Aggregate and conversion checks.
- Detection of unusual values and potential anomalies.

### Key Validation Findings

- All 40 fund master AMFI codes matched the NAV history dataset.
- No unmatched AMFI codes were found in the main NAV, performance and transaction datasets.
- Portfolio holdings contained 34 matched scheme codes.
- Twelve missing monthly SIP YoY growth values in 2022 were expected because prior-year comparison values were unavailable.
- A zero NAV anomaly was identified in the live NAV dataset and retained for source verification.
- Original raw datasets were preserved.

## Key Findings

- Small Cap schemes recorded the highest average three-year return among the categories analysed.
- Direct plans had lower average expense ratios than Regular plans.
- SBI Mutual Fund had the largest AUM among the fund houses represented in the dataset.
- SIP transactions represented approximately 60.15% of recorded investor transactions.
- Investors aged 26–35 formed the largest age group by transaction count.
- The top three fund houses represented approximately 51.86% of the AUM in the analysed dataset.

### Performance Scorecard

The highest composite score in the 40-scheme scorecard was recorded by:

**Mirae Asset Large Cap Fund - Regular - Growth**

- Composite score: 86.25
- Three-year CAGR: approximately 33.99%
- Calculated Sharpe ratio: approximately 1.46

These results describe historical dataset performance and should not be interpreted as predictions of future returns.

## Project Structure

```text
Mutual_Fund_Analytics/
├── data/
│   ├── raw/
│   └── processed/
├── dashboard/
│   └── app.py
├── notebooks/
│   ├── EDA_Analysis.ipynb
│   └── Advanced_Analytics.ipynb
├── reports/
│   ├── advanced_analytics/
│   ├── dashboard_exports/
│   └── statistical reports and charts
├── sql/
│   ├── 01_create_tables.sql
│   ├── schema.sql
│   └── queries.sql
├── Performance_Analytics.ipynb
├── alpha_beta.csv
├── fund_scorecard.csv
├── load_database.py
├── validate_queries.py
├── recommender.py
├── data_ingestion.py
├── data_cleaning.py
├── eda.py
├── live_nav_fetch.py
├── requirements.txt
└── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/anupkumar1911/Mutual_Fund_Analytics.git
cd Mutual_Fund_Analytics
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard

```bash
streamlit run dashboard/app.py
```

### 5. Execute the SQL Validation

If the local SQLite database has been created:

```bash
python validate_queries.py
```

## Main Deliverables

| Deliverable | File |
|---|---|
| Data ingestion | `data_ingestion.py` |
| Data cleaning | `data_cleaning.py` |
| EDA notebook | `notebooks/EDA_Analysis.ipynb` |
| SQLite database loader | `load_database.py` |
| SQL schema | `sql/schema.sql` |
| SQL analytical queries | `sql/queries.sql` |
| Performance analytics | `Performance_Analytics.ipynb` |
| Fund scorecard | `fund_scorecard.csv` |
| Advanced analytics | `notebooks/Advanced_Analytics.ipynb` |
| Fund recommendation | `recommender.py` |
| Interactive dashboard | `dashboard/app.py` |
| Dashboard PDF | `reports/dashboard_exports/mutual_fund_dashboard_report.pdf` |
| Presentation | `Mutual_Fund_Analytics_Presentation.pptx` |

## Conclusion

The Mutual Fund Analytics project demonstrates an end-to-end analytical workflow, from data ingestion and validation to database design, statistical analysis, advanced risk evaluation and interactive dashboard development.

It combines structured financial datasets, Python-based analytics, SQL querying and visual reporting to provide insights into mutual fund performance, investor behaviour, portfolio characteristics and market trends.

**Repository:** https://github.com/anupkumar1911/Mutual_Fund_Analytics

**Note:** This project is developed for educational and analytical purposes. Historical performance and statistical metrics do not guarantee future investment returns.