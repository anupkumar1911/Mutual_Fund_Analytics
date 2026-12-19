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



---

## Internship - Day 1: Project Setup and Data Ingestion (ETL)

### 1. Project Setup
- Created the Mutual Fund Analytics project structure.
- Initialized Git and connected the project to GitHub.
- Created a Python virtual environment.
- Installed the required Python dependencies.

### 2. Dataset Ingestion and Inspection
- Loaded 10 provided CSV datasets using Pandas.
- Inspected dataset dimensions, column names, data types and sample records.
- Checked missing values, duplicate records and statistical summaries.

### 3. Live NAV Data Extraction
Used the MFAPI API to retrieve historical NAV records for six mutual fund schemes:

| Scheme | AMFI Code |
|---|---:|
| HDFC Top 100 Direct | 125497 |
| SBI Bluechip | 119551 |
| ICICI Bluechip | 120503 |
| Nippon Large Cap | 118632 |
| Axis Bluechip | 119092 |
| Kotak Bluechip | 120841 |

- Total NAV records retrieved: 20,619
- Schemes successfully fetched: 6
- Output: `data/raw/live_nav_data.csv`

### 4. Fund Master Exploration
- Fund houses: 10
- Main categories: 2
- Subcategories: 12
- Risk grades: 5

AMFI codes are numeric identifiers used to identify mutual fund schemes and plans. Different plans can have different scheme codes.

### 5. Data Quality and AMFI Validation

Compared unique AMFI codes in `fund_master` with those in `nav_history`.

| Validation | Result |
|---|---:|
| Fund master records | 40 |
| Unique fund master codes | 40 |
| NAV history records | 46,000 |
| Unique NAV history codes | 40 |
| Matched codes | 40 |
| Missing codes | 0 |
| Null codes in fund master | 0 |
| Null codes in NAV history | 0 |

**Result:** All 40 unique AMFI codes in the fund master dataset were found in NAV history.

Detailed validation output: `reports/data_quality_summary.csv`

### 6. Day 1 Python Files

| File | Purpose |
|---|---|
| `data_ingestion.py` | CSV dataset loading and inspection |
| `live_nav_fetch.py` | NAV extraction using MFAPI |
| `explore_fund_master.py` | Fund master exploration |
| `validate.py` | Processed dataset and AMFI validation |
| `requirements.txt` | Python dependencies |

### 7. Execution Commands

```bash
python data_ingestion.py
python live_nav_fetch.py
python explore_fund_master.py
python validate.py
```

### 8. Dependencies

All nine required dependencies are listed in `requirements.txt`.

Dependency verification: `pip check` returned no broken requirements.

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

## Data Validation and Quality Checks

### Objective

Validated all 11 CSV datasets to check data accuracy, consistency, completeness, and reliability before further analysis.

### Validation Methods

- Checked dataset dimensions, columns, and data types.
- Identified missing and duplicate records.
- Validated date formats and date ranges.
- Checked negative and zero numerical values.
- Verified unique identifiers and duplicate combinations.
- Checked AMFI code consistency across datasets.
- Validated financial calculations and aggregate totals.
- Identified unusual values and potential data anomalies.

### Dataset Validation Summary

| Dataset | Records | Status |
|---|---:|---|
| Fund Master | 40 | Passed |
| NAV History | 46,000 | Passed |
| AUM by Fund House | 90 | Passed |
| Monthly SIP Inflows | 48 | Passed with expected missing values |
| Category Inflows | 144 | Passed |
| Industry Folio Count | 21 | Passed |
| Scheme Performance | 40 | Passed; outliers flagged |
| Investor Transactions | 32,778 | Passed |
| Portfolio Holdings | 322 | Passed |
| Benchmark Indices | 8,050 | Passed |
| Live NAV Data | 20,619 | One anomaly flagged |

### Key Validation Findings

1. **Fund Master and NAV History**
   - No missing values or duplicate records.
   - All 40 unique AMFI codes matched between the fund master and NAV history.
   - NAV values were positive and scheme-date combinations were unique.

2. **Live NAV Data**
   - Six unique schemes were identified.
   - One zero NAV anomaly was found for ICICI Bluechip (scheme code: 120503), dated 07-04-2013.
   - The original record was retained and flagged for source verification.

3. **Monthly SIP Inflows**
   - Twelve missing YoY growth values for 2022 were expected because previous-year comparison data was unavailable.

4. **AUM by Fund House**
   - No missing or duplicate records.
   - AUM conversion values were cross-checked with zero mismatches.

5. **Portfolio Holdings and Industry Folio Count**
   - Portfolio weights were approximately 100% per fund, with minor rounding differences.
   - Folio category totals differed from overall totals by at most 0.01 crore due to rounding.

6. **Scheme Performance**
   - No missing or duplicate records.
   - Negative maximum drawdown values were expected.
   - Unusually high Sharpe and Sortino ratios in some liquid funds were flagged for further verification.

### Overall Conclusion

All 11 datasets were inspected using Python and Pandas. The validation checks confirmed that the datasets were generally consistent and suitable for further analysis.

Expected missing values, rounding differences, unusual performance metrics, and the zero NAV anomaly were documented. Original raw datasets were preserved without modifying source records.



## Setup Instructions

 1. Clone the repository

```bash
git clone https://github.com/anupkumar1911/Mutual_Fund_Analytics.git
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