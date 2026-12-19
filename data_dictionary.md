# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This data dictionary documents the SQLite star schema developed for the Mutual Fund Analytics project.

**Database:** `bluestock_mf.db`

**Database technology:** SQLite

**ETL technologies:** Python, Pandas, SQLAlchemy

The database contains six tables: two dimension tables and four fact tables.

---

## 2. Database Schema

### 2.1 dim_fund

**Purpose:** Stores mutual fund scheme master information.

**Grain:** One record per mutual fund scheme.

| Column | Data Type | Description | Source |
|---|---|---|---|
| fund_key | INTEGER | Surrogate primary key | Generated |
| amfi_code | INTEGER | Unique AMFI scheme identifier | Fund Master |
| fund_house | TEXT | Mutual fund company name | Fund Master |
| scheme_name | TEXT | Mutual fund scheme name | Fund Master |
| category | TEXT | Broad fund category | Fund Master |
| sub_category | TEXT | Scheme sub-category | Fund Master |
| plan | TEXT | Direct or Regular plan | Fund Master |
| launch_date | TEXT | Scheme launch date | Fund Master |
| benchmark | TEXT | Benchmark index | Fund Master |
| expense_ratio_pct | REAL | Expense ratio percentage | Fund Master |
| exit_load_pct | REAL | Exit load percentage | Fund Master |
| min_sip_amount | REAL | Minimum SIP investment amount | Fund Master |
| min_lumpsum_amount | REAL | Minimum lump sum investment | Fund Master |
| fund_manager | TEXT | Fund manager name | Fund Master |
| risk_category | TEXT | Risk classification | Fund Master |
| sebi_category_code | TEXT | SEBI category code | Fund Master |

**Primary Key:** fund_key

**Unique Key:** amfi_code

---

### 2.2 dim_date

**Purpose:** Provides calendar attributes for time-based analysis.

**Grain:** One record per calendar date.

| Column | Data Type | Description | Source |
|---|---|---|---|
| date_key | INTEGER | Date key in YYYYMMDD format | Generated |
| full_date | TEXT | Calendar date in YYYY-MM-DD format | Source dates |
| year | INTEGER | Calendar year | Derived |
| quarter | INTEGER | Calendar quarter | Derived |
| month | INTEGER | Month number | Derived |
| month_name | TEXT | Month name | Derived |
| day | INTEGER | Day of month | Derived |
| day_of_week | TEXT | Day of the week | Derived |

**Primary Key:** date_key

**Unique Key:** full_date

---

### 2.3 fact_nav

**Purpose:** Stores historical Net Asset Value records for mutual fund schemes.

**Grain:** One record per scheme per date.

| Column | Data Type | Description | Source |
|---|---|---|---|
| fund_key | INTEGER | Reference to mutual fund scheme | dim_fund |
| date_key | INTEGER | Reference to calendar date | dim_date |
| nav | REAL | Net Asset Value of the scheme | NAV History |

**Composite Primary Key:** fund_key, date_key

**Foreign Keys:** fund_key, date_key

**Validation:** NAV must be greater than zero.

---

### 2.4 fact_aum

**Purpose:** Stores Assets Under Management information by fund house and date.

**Grain:** One record per fund house per date.

| Column | Data Type | Description | Source |
|---|---|---|---|
| aum_key | INTEGER | Surrogate primary key | Generated |
| date_key | INTEGER | Reference to calendar date | dim_date |
| fund_house | TEXT | Mutual fund company name | AUM by Fund House |
| aum_lakh_crore | REAL | AUM in lakh crore | AUM by Fund House |
| aum_crore | REAL | AUM in crore | AUM by Fund House |
| num_schemes | INTEGER | Number of schemes managed | AUM by Fund House |

**Primary Key:** aum_key

**Foreign Key:** date_key

**Note:** AUM source data is aggregated at fund-house level, not individual scheme level.

---

### 2.5 fact_transactions

**Purpose:** Stores investor transaction information.

**Grain:** One record per investor transaction.

| Column | Data Type | Description | Source |
|---|---|---|---|
| transaction_key | INTEGER | Surrogate primary key | Generated |
| investor_id | TEXT | Investor identifier | Investor Transactions |
| date_key | INTEGER | Transaction date reference | dim_date |
| fund_key | INTEGER | Mutual fund scheme reference | dim_fund |
| transaction_type | TEXT | SIP, Lumpsum, or Redemption | Investor Transactions |
| amount_inr | REAL | Transaction amount in INR | Investor Transactions |
| state | TEXT | Investor state | Investor Transactions |
| city | TEXT | Investor city | Investor Transactions |
| city_tier | TEXT | City classification | Investor Transactions |
| age_group | TEXT | Investor age group | Investor Transactions |
| gender | TEXT | Investor gender field | Investor Transactions |
| annual_income_lakh | REAL | Annual income in lakh | Investor Transactions |
| payment_mode | TEXT | Payment method | Investor Transactions |
| kyc_status | TEXT | Verified or Pending | Investor Transactions |

**Primary Key:** transaction_key

**Foreign Keys:** date_key, fund_key

**Validation:** Transaction amount must be positive. Transaction type and KYC status are restricted to valid categories.

---

### 2.6 fact_performance

**Purpose:** Stores scheme performance and risk metrics.

**Grain:** One record per mutual fund scheme.

| Column | Data Type | Description | Source |
|---|---|---|---|
| performance_key | INTEGER | Surrogate primary key | Generated |
| fund_key | INTEGER | Mutual fund scheme reference | dim_fund |
| return_1yr_pct | REAL | One-year return percentage | Scheme Performance |
| return_3yr_pct | REAL | Three-year return percentage | Scheme Performance |
| return_5yr_pct | REAL | Five-year return percentage | Scheme Performance |
| benchmark_3yr_pct | REAL | Three-year benchmark return | Scheme Performance |
| alpha | REAL | Alpha performance metric | Scheme Performance |
| beta | REAL | Beta risk metric | Scheme Performance |
| sharpe_ratio | REAL | Risk-adjusted return metric | Scheme Performance |
| sortino_ratio | REAL | Downside-risk-adjusted return metric | Scheme Performance |
| std_dev_ann_pct | REAL | Annualized standard deviation | Scheme Performance |
| max_drawdown_pct | REAL | Maximum observed drawdown | Scheme Performance |
| aum_crore | REAL | Scheme AUM in crore | Scheme Performance |
| expense_ratio_pct | REAL | Scheme expense ratio | Scheme Performance |
| morningstar_rating | INTEGER | Morningstar rating | Scheme Performance |
| risk_grade | TEXT | Scheme risk grade | Scheme Performance |

**Primary Key:** performance_key

**Unique Key:** fund_key

**Foreign Key:** fund_key

**Note:** The source performance dataset does not contain a reporting date. Therefore, this table stores the supplied performance snapshot without a date reference.

---

## 3. Relationships

- dim_fund → fact_nav: One-to-many
- dim_date → fact_nav: One-to-many
- dim_date → fact_aum: One-to-many
- dim_fund → fact_transactions: One-to-many
- dim_date → fact_transactions: One-to-many
- dim_fund → fact_performance: One-to-one

---

## 4. Data Sources

The database was populated from cleaned CSV files in `data/processed/`.

| Dataset | Database Table |
|---|---|
| Fund Master | dim_fund |
| NAV History | fact_nav |
| AUM by Fund House | fact_aum |
| Investor Transactions | fact_transactions |
| Scheme Performance | fact_performance |
| Combined source dates | dim_date |

Other cleaned datasets, including monthly SIP inflows, category inflows, industry folio count, portfolio holdings, and benchmark indices, are retained in `data/processed/` as separate analytical datasets.

---

## 5. Data Cleaning and Validation

The following cleaning operations were performed:

- Standardized text fields and removed unnecessary whitespace.
- Parsed date fields into consistent date formats.
- Converted numeric columns to appropriate numeric types.
- Removed duplicate records where applicable.
- Validated positive NAV and transaction amounts.
- Standardized transaction types and KYC values.
- Checked AMFI scheme-code relationships.
- Checked missing values and invalid dates.
- Preserved expected missing YoY growth values where the prior-year baseline was unavailable.

The SQLite database passed foreign-key validation with no violations.

---

## 6. Database Summary

| Table | Records |
|---|---:|
| dim_fund | 40 |
| dim_date | 1,297 |
| fact_nav | 46,000 |
| fact_aum | 90 |
| fact_transactions | 32,778 |
| fact_performance | 40 |
| **Total** | **80,245** |

All 10 analytical SQL queries executed successfully.
