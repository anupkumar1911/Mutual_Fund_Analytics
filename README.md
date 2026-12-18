# Mutual Fund Analytics

## Project Overview

Mutual Fund Analytics is a data analytics project focused on exploring mutual fund performance, NAV trends, fund-house assets under management, investor transactions, portfolio holdings, and industry-level trends.

The project uses Python, PostgreSQL, SQL, and data visualization to clean, validate, analyze, and present financial datasets.

## Project Objectives

- Clean and prepare raw mutual fund datasets.
- Design and create relational tables in PostgreSQL.
- Validate primary keys, duplicate records, NULL values, and data quality.
- Analyze historical NAV and scheme performance.
- Compare fund categories and Direct versus Regular plans.
- Examine AUM distribution across fund houses.
- Analyze investor transaction patterns.
- Study portfolio holdings, SIP inflows, benchmark indices, and industry folio trends.
- Generate statistical reports and visualizations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| PostgreSQL | Relational database |
| SQL | Data querying and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive visualization |
| SciPy | Statistical analysis |
| Jupyter | Exploratory analysis |

## Dataset Overview

The project contains 10 datasets:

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

### Database summary

- Total records: 87,533
- Total tables: 10
- Mutual fund schemes: 40
- Fund houses represented in AUM dataset: 10

The datasets cover different reporting periods. Results should be interpreted within the scope of the available datasets and should not be treated as a complete representation of the Indian mutual fund industry.

## Database Design

The PostgreSQL database contains 10 relational tables.

Primary keys were identified and validated. Foreign-key relationships were established for fund-related records.

Validation included:
- Duplicate primary-key combinations
- NULL values in key columns
- Referential integrity
- Table record counts

## Analysis Performed

 1. Fund Performance Analysis

- Category-wise scheme returns
- Direct versus Regular plan comparison
- Expense ratio comparison
- Sharpe ratio analysis
- Top-performing schemes

 2. NAV Analysis

- Historical NAV trends
- Period returns
- Annualized returns (CAGR)
- Scheme-level comparisons

 3. AUM Analysis

- Fund-house-wise AUM distribution
- Market-share comparison within the dataset
- Fund-house ranking

 4. Investor Transaction Analysis

- SIP, lump-sum, and redemption distribution
- Monthly transaction trends
- Age-group and gender distribution
- State-wise and city-tier analysis
- Payment-mode and KYC distribution

 5. Portfolio Holdings Analysis

- Frequently held stocks
- Stock allocation and portfolio weights
- Sector-level exposure
- Portfolio concentration

 6. Other Analyses

- Monthly SIP inflows
- Category-wise inflows
- Benchmark index trends
- Industry folio growth
- Data quality and validation reports

### Transaction Amount Distribution

![Transaction Amount Distribution](reports/transaction_amount_distribution.png)



### Monthly SIP Inflows Trend

![Monthly SIP Inflows Trend](reports/monthly_sip_inflows.png)



### Investor Age Distribution

![Investor Age Distribution](reports/investor_age_distribution.png)



### Top 10 Mutual Fund Schemes by 3-Year Returns

![Top 10 Schemes by 3-Year Returns](reports/top_10_schemes_3yr_returns.png)


### Top 10 Mutual Fund Houses by AUM

![Fund House AUM Comparison](reports/fund_house_aum_comparison.png)



### Top 10 Mutual Fund Schemes by Sharpe Ratio

![Top 10 Schemes by Sharpe Ratio](reports/top_10_schemes_sharpe_ratio.png)



### Mutual Fund Risk vs Return Analysis

![Risk vs Return Analysis](reports/risk_vs_return_analysis.png)


### Category-wise Average 3-Year Mutual Fund Returns

![Category-wise Performance](reports/category_wise_performance.png)



### Investor Transaction Type Distribution

![Investor Transaction Type Distribution](reports/transaction_type_distribution.png)



## Key Findings

- Small Cap schemes recorded the highest average three-year return among the categories analyzed.
- Direct plans had lower average expense ratios than their matched Regular plans.
- SBI Mutual Fund had the largest AUM among the fund houses represented in the dataset.
- SIP transactions represented approximately 60.15% of recorded investor transactions.
- Investors aged 26–35 represented the largest age group by transaction count.
- The top three fund houses accounted for approximately 51.86% of the AUM represented in the dataset.

These findings are descriptive results from the available datasets, not investment recommendations.

## Project Structure

```text
Mutual_Fund_Analytics/
├── data/
│   ├── raw/
│   └── processed/
├── reports/
│   └── charts/
├── sql/
│   └── 01_create_tables.sql
├── data_cleaning.py
├── data_ingestion.py
├── eda.py
├── inspect_database_schema.py
├── validate.py
├── validate.data.py
├── verify_primary_keys.py
├── requirements.txt
└── README.md
```

## Setup Instructions

 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Mutual_Fund_Analytics.git
cd Mutual_Fund_Analytics
```

 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

 3. Install dependencies

```bash
pip install -r requirements.txt
```
 4. Configure PostgreSQL

- Install and start PostgreSQL.
- Create a database named `mutual_fund_analytics`.
- Execute `sql/01_create_tables.sql` to create the database tables.
- Configure your database connection settings before running the ingestion scripts.