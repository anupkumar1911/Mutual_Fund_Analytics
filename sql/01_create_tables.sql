-- ===========================================================
--- MUTUAL FUND ANALYTICS
--- TABLE 1 : FUND MASTER
-- ===========================================================

CREATE TABLE fund_master(amfi_code BIGINT PRIMARY KEY,
                                          fund_house VARCHAR(150) NOT NULL,
                                                                  scheme_name VARCHAR(250) NOT NULL,
                                                                                           category VARCHAR(100),
                                                                                                    sub_category VARCHAR(100),
                                                                                                                 plan VARCHAR(50),
                                                                                                                      launch_date DATE, benchmark VARCHAR(200),
                                                                                                                                                  expense_ratio_pct NUMERIC(8, 4),
                                                                                                                                                                    exit_load_pct NUMERIC(8, 4),
                                                                                                                                                                                  min_sip_amount NUMERIC(15, 2),
                                                                                                                                                                                                 min_lumpsum_amount NUMERIC(15, 2),
                                                                                                                                                                                                                    fund_manager VARCHAR(150),
                                                                                                                                                                                                                                 risk_category VARCHAR(50),
                                                                                                                                                                                                                                               sebi_category_code VARCHAR(50));


SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
    AND table_name = 'fund_master';


SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name = 'fund_master'
ORDER BY ordinal_position;

-- ====================================================
--- TABLE 2: INVESTOR TRANSACTIONS
-- ====================================================

CREATE TABLE investor_transactions(transaction_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                                                                                      investor_id VARCHAR (100) NOT NULL,
                                                                                                                transaction_date DATE NOT NULL,
                                                                                                                                      amfi_code BIGINT NOT NULL,
                                                                                                                                                       transaction_type VARCHAR(50),
                                                                                                                                                                        amount_inr NUMERIC(15, 2),
                                                                                                                                                                                   state VARCHAR(100),
                                                                                                                                                                                         city VARCHAR(100),
                                                                                                                                                                                              city_tier VARCHAR(50),
                                                                                                                                                                                                        age_group VARCHAR(50),
                                                                                                                                                                                                                  gender VARCHAR(30),
                                                                                                                                                                                                                         annual_income_lakh NUMERIC(12, 2),
                                                                                                                                                                                                                                            payment_mode VARCHAR(50),
                                                                                                                                                                                                                                                         kyc_status VARCHAR(50),
                                                                                                                                                                                                                                                                    CONSTRAINT fk_transaction_fund
                                   FOREIGN KEY(amfi_code) REFERENCES fund_master(amfi_code));

--===============================================
--- TABLE 3: PORTFOLIO HOLDINGS
--===============================================

SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name = 'portfolio_holdings'
ORDER BY ordinal_position;

-- =====================================================
-- TABLE 4: BENCHMARK INDICES
-- =====================================================

CREATE TABLE benchmark_indices (date DATE NOT NULL,
                                          index_name VARCHAR(150) NOT NULL,
                                                                  close_value NUMERIC(15, 4) NOT NULL,
                                                                                             CONSTRAINT pk_benchmark_indices PRIMARY KEY (date, index_name));

-- =====================================================
-- TABLE 5: AUM BY FUND HOUSE
-- =====================================================

SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name = 'aum_by_fund_house'
ORDER BY ordinal_position;

-- =====================================================
-- TABLE 6: MONTHLY SIP INFLOWS
-- =====================================================

SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name = 'monthly_sip_inflows'
ORDER BY ordinal_position;

-- =====================================================
-- TABLE 7: CATEGORY INFLOWS
-- =====================================================

CREATE TABLE category_inflows (month DATE NOT NULL,
                                          category VARCHAR(100) NOT NULL,
                                                                net_inflow_crore NUMERIC(15, 2),
                                                                                 CONSTRAINT pk_category_inflows PRIMARY KEY (month,
                                                                                                                             category));


SELECT kcu.column_name,
       kcu.ordinal_position
FROM information_schema.table_constraints tc
JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
AND tc.constraint_schema = kcu.constraint_schema
WHERE tc.table_name = 'category_inflows'
    AND tc.constraint_type = 'PRIMARY KEY'
ORDER BY kcu.ordinal_position;


SELECT constraint_name,
       constraint_type
FROM information_schema.table_constraints
WHERE table_name = 'category_inflows';


SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_name = 'industry_folio_count'
ORDER BY ordinal_position;

---===================================================
---- TABLE 9: SCHEMA PERFORMANCE
----==================================================

CREATE TABLE scheme_performance (amfi_code INTEGER PRIMARY KEY,
                                                   scheme_name VARCHAR(255) NOT NULL,
                                                                            fund_house VARCHAR(150) NOT NULL,
                                                                                                    category VARCHAR(100) NOT NULL,
                                                                                                                          plan VARCHAR(50),
                                                                                                                               return_1yr_pct NUMERIC(10, 4),
                                                                                                                                              return_3yr_pct NUMERIC(10, 4),
                                                                                                                                                             return_5yr_pct NUMERIC(10, 4),
                                                                                                                                                                            benchmark_3yr_pct NUMERIC(10, 4),
                                                                                                                                                                                              alpha NUMERIC(10, 4),
                                                                                                                                                                                                    beta NUMERIC(10, 4),
                                                                                                                                                                                                         sharpe_ratio NUMERIC(10, 4),
                                                                                                                                                                                                                      sortino_ratio NUMERIC(10, 4),
                                                                                                                                                                                                                                    std_dev_ann_pct NUMERIC(10, 4),
                                                                                                                                                                                                                                                    max_drawdown_pct NUMERIC(10, 4),
                                                                                                                                                                                                                                                                     aum_crore NUMERIC(18, 2),
                                                                                                                                                                                                                                                                               expense_ratio_pct NUMERIC(10, 4),
                                                                                                                                                                                                                                                                                                 morningstar_rating INTEGER, risk_grade VARCHAR(50),
                                                                                                                                                                                                                                                                                                                                        CONSTRAINT fk_scheme_performance_fund
                                 FOREIGN KEY (amfi_code) REFERENCES fund_master(amfi_code));


SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_name = 'scheme_performance'
ORDER BY ordinal_position;


SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;

---====================================================
---- TABLE 10: NAV HISTORY
---====================================================

CREATE TABLE nav_history (amfi_code INTEGER NOT NULL, date DATE NOT NULL,
                                                                nav NUMERIC(15, 6) NOT NULL,
                                                                                   CONSTRAINT pk_nav_history PRIMARY KEY (amfi_code, date), CONSTRAINT fk_nav_history_fund
                          FOREIGN KEY (amfi_code) REFERENCES fund_master(amfi_code),
                                                             CONSTRAINT chk_nav_positive CHECK (nav > 0));


SELECT column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_name = 'nav_history'
ORDER BY ordinal_position;


SELECT constraint_name,
       constraint_type
FROM information_schema.table_constraints
WHERE table_name = 'nav_history';


SELECT *
FROM fund_master
LIMIT 10;


SELECT *
FROM fund_master
LIMIT 10;


SELECT COUNT(*) AS total_funds
FROM fund_master;


SELECT amfi_code,
       COUNT(*)
FROM fund_master
GROUP BY amfi_code
HAVING COUNT(*) > 1;


SELECT COUNT(*) FILTER (
                        WHERE amfi_code IS NULL) AS missing_amfi,
       COUNT(*) FILTER (
                        WHERE scheme_name IS NULL) AS missing_scheme,
       COUNT(*) FILTER (
                        WHERE fund_house IS NULL) AS missing_fund_house,
       COUNT(*) FILTER (
                        WHERE category IS NULL) AS missing_category
FROM fund_master;


SELECT category,
       COUNT(*) AS total_funds
FROM fund_master
GROUP BY category
ORDER BY total_funds DESC;


SELECT sub_category,
       COUNT(*) AS total_funds
FROM fund_master
GROUP BY sub_category
ORDER BY total_funds DESC;


SELECT scheme_name,
       category,
       sub_category,
       expense_ratio_pct
FROM fund_master
ORDER BY expense_ratio_pct DESC
LIMIT 10;


SELECT MAX(expense_ratio_pct) AS highest_expense,
       MIN(expense_ratio_pct) AS lowest_expense,
       ROUND(AVG(expense_ratio_pct), 4) AS average_expense
FROM fund_master;


SELECT category,
       COUNT(*) AS total_funds,
       ROUND(AVG(expense_ratio_pct), 4) AS avg_expense,
       MAX(expense_ratio_pct) AS highest_expense,
       MIN(expense_ratio_pct) AS lowest_expense
FROM fund_master
GROUP BY category;


SELECT risk_category,
       COUNT(*) AS total_funds
FROM fund_master
GROUP BY risk_category
ORDER BY total_funds DESC;


SELECT fund_manager,
       COUNT(*) AS total_funds
FROM fund_master
GROUP BY fund_manager
ORDER BY total_funds DESC;


SELECT category,
       COUNT(*) AS total_funds,
       ROUND(AVG(exit_load_pct), 4) AS avg_exit_load,
       MAX(exit_load_pct) AS highest_exit_load,
       MIN(exit_load_pct) AS lowest_exit_load
FROM fund_master
GROUP BY category;


SELECT category,
       COUNT(*) AS total_funds,
       ROUND(AVG(min_sip_amount), 2) AS avg_min_sip,
       ROUND(AVG(min_lumpsum_amount), 2) AS avg_min_lumpsum,
       MIN(min_sip_amount) AS lowest_sip,
       MIN(min_lumpsum_amount) AS lowest_lumpsum
FROM fund_master
GROUP BY category;


SELECT COUNT(*) AS total_funds,
       COUNT(DISTINCT fund_house) AS total_fund_houses,
       COUNT(DISTINCT fund_manager) AS total_managers,
       COUNT(DISTINCT category) AS total_categories,
       ROUND(AVG(expense_ratio_pct), 4) AS avg_expense_ratio,
       ROUND(AVG(exit_load_pct), 4) AS avg_exit_load,
       ROUND(AVG(min_sip_amount), 2) AS avg_min_sip,
       ROUND(AVG(min_lumpsum_amount), 2) AS avg_min_lumpsum
FROM fund_master;

-- TABLE 1: PORTFOLIO HOLDINGS

CREATE TABLE IF NOT EXISTS portfolio_holdings (amfi_code BIGINT NOT NULL,
                                                                stock_symbol VARCHAR(50),
                                                                             stock_name VARCHAR(200),
                                                                                        sector VARCHAR(150),
                                                                                               weight_pct NUMERIC(10, 4),
                                                                                                          market_value_cr NUMERIC(18, 2),
                                                                                                                          current_price_inr NUMERIC(15, 4),
                                                                                                                                            portfolio_date DATE NOT NULL,
                                                                                                                                                                PRIMARY KEY (amfi_code,
                                                                                                                                                                             stock_symbol,
                                                                                                                                                                             portfolio_date),
                                               FOREIGN KEY (amfi_code) REFERENCES fund_master(amfi_code));

-- TABLE 2: AUM BY FUND HOUSE

CREATE TABLE IF NOT EXISTS aum_by_fund_house (date DATE NOT NULL,
                                                        fund_house VARCHAR(150) NOT NULL,
                                                                                aum_lakh_crore NUMERIC(18, 4),
                                                                                               aum_crore NUMERIC(18, 2),
                                                                                                         num_schemes INTEGER, PRIMARY KEY (date, fund_house));

-- TABLE 3: MONTHLY SIP INFLOWS

CREATE TABLE IF NOT EXISTS monthly_sip_inflows (month DATE PRIMARY KEY,
                                                           sip_inflow_crore NUMERIC(18, 2),
                                                                            active_sip_accounts_crore NUMERIC(15, 4),
                                                                                                      new_sip_accounts_lakh NUMERIC(15, 4),
                                                                                                                            sip_aum_lakh_crore NUMERIC(18, 4),
                                                                                                                                               yoy_growth_pct NUMERIC(10, 4));

-- TABLE 4: INDUSTRY FOLIO COUNT

CREATE TABLE IF NOT EXISTS industry_folio_count (month DATE PRIMARY KEY,
                                                            total_folios_crore NUMERIC(15, 4),
                                                                               equity_folios_crore NUMERIC(15, 4),
                                                                                                   debt_folios_crore NUMERIC(15, 4),
                                                                                                                     hybrid_folios_crore NUMERIC(15, 4),
                                                                                                                                         others_folios_crore NUMERIC(15, 4));


SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;


SELECT 'fund_master' AS table_name,
       COUNT(*) AS total_rows
FROM fund_master
UNION ALL
SELECT 'nav_history',
       COUNT(*)
FROM nav_history
UNION ALL
SELECT 'scheme_performance',
       COUNT(*)
FROM scheme_performance
UNION ALL
SELECT 'portfolio_holdings',
       COUNT(*)
FROM portfolio_holdings
UNION ALL
SELECT 'aum_by_fund_house',
       COUNT(*)
FROM aum_by_fund_house
UNION ALL
SELECT 'category_inflows',
       COUNT(*)
FROM category_inflows
UNION ALL
SELECT 'monthly_sip_inflows',
       COUNT(*)
FROM monthly_sip_inflows
UNION ALL
SELECT 'investor_transactions',
       COUNT(*)
FROM investor_transactions
UNION ALL
SELECT 'benchmark_indices',
       COUNT(*)
FROM benchmark_indices
UNION ALL
SELECT 'industry_folio_count',
       COUNT(*)
FROM industry_folio_count;


SELECT table_name,
       column_name,
       data_type,
       is_nullable
FROM information_schema.columns
WHERE table_schema = 'public'
    AND table_name IN ('scheme_performance',
                       'category_inflows',
                       'industry_folio_count')
ORDER BY table_name,
         ordinal_position;


SELECT tc.table_name,
       tc.constraint_name,
       tc.constraint_type,
       kcu.column_name
FROM information_schema.table_constraints tc
LEFT JOIN information_schema.key_column_usage kcu ON tc.constraint_name = kcu.constraint_name
AND tc.table_schema = kcu.table_schema
WHERE tc.table_schema = 'public'
    AND tc.constraint_type IN ('PRIMARY KEY',
                               'FOREIGN KEY')
ORDER BY tc.table_name,
         tc.constraint_type,
         kcu.ordinal_position;


SELECT conname AS constraint_name,
       conrelid::regclass AS child_table,
       confrelid::regclass AS parent_table,
       convalidated AS is_validated
FROM pg_constraint
WHERE contype = 'f'
    AND connamespace = 'public'::regnamespace
ORDER BY child_table;


CREATE TEMP TABLE null_audit (table_name TEXT, column_name TEXT, null_count BIGINT);

DO $$
DECLARE
    col RECORD;
    missing_count BIGINT;
BEGIN
    FOR col IN
        SELECT table_name, column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position
    LOOP
        EXECUTE format(
            'SELECT COUNT(*) FROM %I WHERE %I IS NULL',
            col.table_name,
            col.column_name
        )
        INTO missing_count;

        INSERT INTO null_audit
        VALUES (
            col.table_name,
            col.column_name,
            missing_count
        );
    END LOOP;
END $$;


SELECT *
FROM null_audit
WHERE null_count > 0
ORDER BY table_name,
         column_name;


SELECT month,
       yoy_growth_pct
FROM monthly_sip_inflows
WHERE yoy_growth_pct IS NULL
ORDER BY month;


SELECT 'fund_master' AS table_name,
       COUNT(*) AS duplicate_groups
FROM
    (SELECT amfi_code
     FROM fund_master
     GROUP BY amfi_code
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'nav_history',
       COUNT(*)
FROM
    (SELECT amfi_code, date
     FROM nav_history
     GROUP BY amfi_code, date
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'scheme_performance',
       COUNT(*)
FROM
    (SELECT amfi_code
     FROM scheme_performance
     GROUP BY amfi_code
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'portfolio_holdings',
       COUNT(*)
FROM
    (SELECT amfi_code,
            stock_symbol,
            portfolio_date
     FROM portfolio_holdings
     GROUP BY amfi_code,
              stock_symbol,
              portfolio_date
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'aum_by_fund_house',
       COUNT(*)
FROM
    (SELECT date, fund_house
     FROM aum_by_fund_house
     GROUP BY date, fund_house
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'category_inflows',
       COUNT(*)
FROM
    (SELECT month,
            category
     FROM category_inflows
     GROUP BY month,
              category
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'monthly_sip_inflows',
       COUNT(*)
FROM
    (SELECT month
     FROM monthly_sip_inflows
     GROUP BY month
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'investor_transactions',
       COUNT(*)
FROM
    (SELECT transaction_id
     FROM investor_transactions
     GROUP BY transaction_id
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'benchmark_indices',
       COUNT(*)
FROM
    (SELECT date, index_name
     FROM benchmark_indices
     GROUP BY date, index_name
     HAVING COUNT(*) > 1) d
UNION ALL
SELECT 'industry_folio_count',
       COUNT(*)
FROM
    (SELECT month
     FROM industry_folio_count
     GROUP BY month
     HAVING COUNT(*) > 1) d;


SELECT scheme_name,
       fund_house,
       category,
       plan,
       return_3yr_pct,
       sharpe_ratio,
       expense_ratio_pct
FROM scheme_performance
WHERE return_3yr_pct IS NOT NULL
ORDER BY return_3yr_pct DESC
LIMIT 10;


SELECT category,
       COUNT(*) AS total_schemes,
       ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return,
       ROUND(MAX(return_3yr_pct), 2) AS highest_3yr_return,
       ROUND(MIN(return_3yr_pct), 2) AS lowest_3yr_return,
       ROUND(AVG(sharpe_ratio), 2) AS avg_sharpe_ratio,
       ROUND(AVG(expense_ratio_pct), 2) AS avg_expense_ratio
FROM scheme_performance
GROUP BY category
ORDER BY avg_3yr_return DESC;


SELECT plan,
       COUNT(*) AS total_schemes,
       ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return,
       ROUND(AVG(sharpe_ratio), 2) AS avg_sharpe_ratio,
       ROUND(AVG(expense_ratio_pct), 2) AS avg_expense_ratio
FROM scheme_performance
GROUP BY plan
ORDER BY plan;


SELECT REPLACE(REPLACE(REPLACE(scheme_name, ' - Direct', ''), ' - Regular', ''), ' Direct', '') AS base_scheme_name,
       COUNT(*) AS plan_count,
       STRING_AGG(plan, ', ') AS available_plans,
       ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return
FROM scheme_performance
GROUP BY base_scheme_name
HAVING COUNT(DISTINCT plan) = 2
ORDER BY base_scheme_name;


SELECT scheme_name,
       plan,
       return_3yr_pct,
       sharpe_ratio,
       expense_ratio_pct
FROM scheme_performance
WHERE scheme_name ILIKE ANY (ARRAY[ '%Axis Bluechip%',
                                    '%HDFC Mid-Cap Opportunities%',
                                    '%HDFC Top 100%',
                                    '%ICICI Pru Bluechip%',
                                    '%Nippon India Large Cap%',
                                    '%SBI Bluechip%',
                                    '%SBI Small Cap%' ])
ORDER BY scheme_name,
         plan;


SELECT d.scheme_name AS fund_name,
       d.return_3yr_pct AS direct_return,
       r.return_3yr_pct AS regular_return,
       ROUND(d.return_3yr_pct - r.return_3yr_pct, 2) AS return_difference,
       d.expense_ratio_pct AS direct_expense,
       r.expense_ratio_pct AS regular_expense,
       ROUND(r.expense_ratio_pct - d.expense_ratio_pct, 2) AS expense_difference
FROM scheme_performance d
JOIN scheme_performance r ON REPLACE(REPLACE(d.scheme_name, 'Direct', ''), 'Direct Plan', '') = REPLACE(REPLACE(r.scheme_name, 'Regular', ''), 'Regular Plan', '')
WHERE d.plan = 'Direct'
    AND r.plan = 'Regular'
ORDER BY return_difference DESC;


SELECT amfi_code, date, nav
FROM nav_history
ORDER BY date DESC
LIMIT 15;


SELECT DISTINCT ON (amfi_code) amfi_code, date, nav
FROM nav_history
ORDER BY amfi_code, date DESC;


SELECT fm.amfi_code,
       fm.scheme_name,
       fm.fund_house,
       fm.category,
       nh.date AS latest_nav_date,
       nh.nav AS latest_nav
FROM fund_master fm
JOIN nav_history nh ON fm.amfi_code = nh.amfi_code
WHERE nh.date =
        (SELECT MAX(nh2.date)
         FROM nav_history nh2
         WHERE nh2.amfi_code = fm.amfi_code)
ORDER BY fm.scheme_name;


SELECT fm.scheme_name,
       MIN(nh.date) AS first_nav_date,
       MAX(nh.date) AS latest_nav_date,
       ROUND((ARRAY_AGG(nh.nav
                        ORDER BY nh.date ASC))[1], 4) AS starting_nav,
       ROUND((ARRAY_AGG(nh.nav
                        ORDER BY nh.date DESC))[1], 4) AS latest_nav,
       ROUND((((ARRAY_AGG(nh.nav
                          ORDER BY nh.date DESC))[1] / (ARRAY_AGG(nh.nav
                                                                  ORDER BY nh.date ASC))[1]) - 1) * 100, 2) AS nav_change_pct
FROM nav_history nh
JOIN fund_master fm ON nh.amfi_code = fm.amfi_code
GROUP BY fm.amfi_code,
         fm.scheme_name
ORDER BY nav_change_pct DESC;

WITH first_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS starting_date,
                        nav AS starting_nav
     FROM nav_history
     ORDER BY amfi_code, date ASC),
     latest_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS ending_date,
                        nav AS ending_nav
     FROM nav_history
     ORDER BY amfi_code, date DESC)
SELECT fm.scheme_name,
       f.starting_date,
       l.ending_date,
       ROUND((POWER(l.ending_nav / f.starting_nav, 365.25 / (l.ending_date - f.starting_date)) - 1) * 100, 2) AS cagr_pct
FROM first_nav f
JOIN latest_nav l ON f.amfi_code = l.amfi_code
JOIN fund_master fm ON f.amfi_code = fm.amfi_code
WHERE f.starting_nav > 0
    AND l.ending_nav > 0
ORDER BY cagr_pct DESC;

WITH nav_comparison AS
    (SELECT amfi_code, date, nav,
                             LAG(nav) OVER (PARTITION BY amfi_code
                                            ORDER BY date) AS previous_nav,
                             LAG(date) OVER (PARTITION BY amfi_code
                                             ORDER BY date) AS previous_date
     FROM nav_history)
SELECT fm.scheme_name,
       nc.date,
       nc.nav,
       nc.previous_date,
       nc.previous_nav,
       ROUND(((nc.nav / nc.previous_nav) - 1) * 100, 4) AS nav_change_pct
FROM nav_comparison nc
JOIN fund_master fm ON nc.amfi_code = fm.amfi_code
WHERE nc.previous_nav IS NOT NULL
ORDER BY nc.date DESC
LIMIT 20;


SELECT fm.scheme_name,
       nh.date,
       nh.nav,
       LAG(nh.nav) OVER (PARTITION BY nh.amfi_code
                         ORDER BY nh.date) AS previous_nav,
       LEAD(nh.nav) OVER (PARTITION BY nh.amfi_code
                          ORDER BY nh.date) AS next_nav
FROM nav_history nh
JOIN fund_master fm ON nh.amfi_code = fm.amfi_code
WHERE nh.amfi_code = 119093
ORDER BY nh.date DESC
LIMIT 10;

WITH first_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS starting_date,
                        nav AS starting_nav
     FROM nav_history
     ORDER BY amfi_code, date ASC),
     latest_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS ending_date,
                        nav AS ending_nav
     FROM nav_history
     ORDER BY amfi_code, date DESC),
     fund_cagr AS
    (SELECT fm.scheme_name,
            ROUND((POWER(l.ending_nav / f.starting_nav, 365.25 / (l.ending_date - f.starting_date)) - 1) * 100, 2) AS cagr_pct
     FROM first_nav f
     JOIN latest_nav l ON f.amfi_code = l.amfi_code
     JOIN fund_master fm ON f.amfi_code = fm.amfi_code)
SELECT scheme_name,
       cagr_pct,
       ROW_NUMBER() OVER (
                          ORDER BY cagr_pct DESC) AS row_number,
       RANK() OVER (
                    ORDER BY cagr_pct DESC) AS rank,
       DENSE_RANK() OVER (
                          ORDER BY cagr_pct DESC) AS dense_rank
FROM fund_cagr
ORDER BY cagr_pct DESC;

WITH first_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS starting_date,
                        nav AS starting_nav
     FROM nav_history
     ORDER BY amfi_code, date ASC),
     latest_nav AS
    (SELECT DISTINCT ON (amfi_code) amfi_code,
                        date AS ending_date,
                        nav AS ending_nav
     FROM nav_history
     ORDER BY amfi_code, date DESC),
     fund_cagr AS
    (SELECT fm.scheme_name,
            ROUND((POWER(l.ending_nav / f.starting_nav, 365.25 / (l.ending_date - f.starting_date)) - 1) * 100, 2) AS cagr_pct
     FROM first_nav f
     JOIN latest_nav l ON f.amfi_code = l.amfi_code
     JOIN fund_master fm ON f.amfi_code = fm.amfi_code)
SELECT scheme_name,
       cagr_pct,
       ROW_NUMBER() OVER (
                          ORDER BY cagr_pct DESC) AS row_number,
       RANK() OVER (
                    ORDER BY cagr_pct DESC) AS rank,
       DENSE_RANK() OVER (
                          ORDER BY cagr_pct DESC) AS dense_rank
FROM fund_cagr
ORDER BY cagr_pct DESC;


SELECT scheme_name,
       category,
       return_3yr_pct,
       RANK() OVER (PARTITION BY category
                    ORDER BY return_3yr_pct DESC) AS category_rank
FROM scheme_performance
ORDER BY category,
         category_rank;


SELECT *
FROM monthly_sip_inflows
ORDER BY month
LIMIT 10;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'monthly_sip_inflows'
ORDER BY ordinal_position;


SELECT month,
       sip_inflow_crore,
       SUM(sip_inflow_crore) OVER (
                                   ORDER BY month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS cumulative_sip_inflow_crore
FROM monthly_sip_inflows
ORDER BY month;


SELECT month,
       sip_inflow_crore,
       ROUND(AVG(sip_inflow_crore) OVER (
                                         ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3_month
FROM monthly_sip_inflows
ORDER BY month;

WITH sip_analysis AS
    (SELECT month,
            sip_inflow_crore,
            LAG(sip_inflow_crore) OVER (
                                        ORDER BY month) AS previous_month_inflow
     FROM monthly_sip_inflows)
SELECT month,
       sip_inflow_crore,
       previous_month_inflow,
       ROUND(((sip_inflow_crore - previous_month_inflow) / previous_month_inflow) * 100, 2) AS mom_growth_pct
FROM sip_analysis
ORDER BY month;

WITH sip_yoy AS
    (SELECT month,
            sip_inflow_crore,
            LAG(sip_inflow_crore, 12) OVER (
                                            ORDER BY month) AS previous_year_inflow
     FROM monthly_sip_inflows)
SELECT month,
       sip_inflow_crore,
       previous_year_inflow,
       ROUND(((sip_inflow_crore - previous_year_inflow) / previous_year_inflow) * 100, 2) AS yoy_growth_pct
FROM sip_yoy
ORDER BY month;


SELECT month,
       sip_inflow_crore
FROM monthly_sip_inflows
ORDER BY sip_inflow_crore DESC
LIMIT 5;


SELECT month,
       sip_inflow_crore
FROM monthly_sip_inflows
ORDER BY sip_inflow_crore ASC
LIMIT 5;


SELECT stock_symbol,
       COUNT(DISTINCT amfi_code) AS number_of_funds
FROM portfolio_holdings
GROUP BY stock_symbol
ORDER BY number_of_funds DESC
LIMIT 10;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'portfolio_holdings'
ORDER BY ordinal_position;


SELECT fm.scheme_name,
       ph.stock_symbol,
       ph.sector,
       ph.weight_pct,
       ph.market_value_cr,
       ph.portfolio_date
FROM portfolio_holdings ph
JOIN fund_master fm ON ph.amfi_code = fm.amfi_code
ORDER BY ph.weight_pct DESC
LIMIT 10;


SELECT sector,
       COUNT(*) AS total_stock_holdings,
       COUNT(DISTINCT amfi_code) AS number_of_funds,
       ROUND(AVG(weight_pct), 2) AS average_weight_pct,
       ROUND(MAX(weight_pct), 2) AS highest_weight_pct
FROM portfolio_holdings
GROUP BY sector
ORDER BY average_weight_pct DESC;


SELECT fm.scheme_name,
       COUNT(*) AS total_stocks,
       ROUND(SUM(ph.market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings ph
JOIN fund_master fm ON ph.amfi_code = fm.amfi_code
GROUP BY fm.amfi_code,
         fm.scheme_name
ORDER BY total_market_value_cr DESC
LIMIT 10;


SELECT fm.scheme_name,
       COUNT(*) AS total_stocks,
       ROUND(MAX(ph.weight_pct), 2) AS highest_stock_weight,
       ROUND(SUM(ph.weight_pct), 2) AS total_weight_pct
FROM portfolio_holdings ph
JOIN fund_master fm ON ph.amfi_code = fm.amfi_code
GROUP BY fm.amfi_code,
         fm.scheme_name
ORDER BY highest_stock_weight DESC;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'aum_by_fund_house'
ORDER BY ordinal_position;


SELECT date, fund_house,
             aum_crore,
             aum_lakh_crore,
             num_schemes
FROM aum_by_fund_house
WHERE date =
        (SELECT MAX(date)
         FROM aum_by_fund_house)
ORDER BY aum_crore DESC
LIMIT 10;

WITH aum_comparison AS
    (SELECT fund_house,
            FIRST_VALUE(aum_crore) OVER (PARTITION BY fund_house
                                         ORDER BY date) AS starting_aum,
            LAST_VALUE(aum_crore) OVER (PARTITION BY fund_house
                                        ORDER BY date ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS ending_aum,
            FIRST_VALUE(date) OVER (PARTITION BY fund_house
                                    ORDER BY date) AS starting_date,
            LAST_VALUE(date) OVER (PARTITION BY fund_house
                                   ORDER BY date ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS ending_date
     FROM aum_by_fund_house)
SELECT DISTINCT fund_house,
                starting_date,
                ending_date,
                starting_aum,
                ending_aum,
                ROUND(ending_aum - starting_aum, 2) AS absolute_change,
                ROUND(((ending_aum - starting_aum) / NULLIF(starting_aum, 0)) * 100, 2) AS growth_pct
FROM aum_comparison
ORDER BY growth_pct DESC;

WITH yearly_aum AS
    (SELECT fund_house, date, aum_crore,
                              LAG(aum_crore, 12) OVER (PARTITION BY fund_house
                                                       ORDER BY date) AS previous_year_aum
     FROM aum_by_fund_house)
SELECT fund_house, date, aum_crore,
                         previous_year_aum,
                         ROUND(((aum_crore - previous_year_aum) / NULLIF(previous_year_aum, 0)) * 100, 2) AS yoy_growth_pct
FROM yearly_aum
WHERE previous_year_aum IS NOT NULL
ORDER BY fund_house, date;


SELECT fund_house,
       COUNT(*) AS total_records,
       MIN(date) AS first_date,
       MAX(date) AS last_date
FROM aum_by_fund_house
GROUP BY fund_house
ORDER BY fund_house;


SELECT DISTINCT date
FROM aum_by_fund_house
ORDER BY date;


SELECT current_aum.fund_house,
       current_aum.date AS current_date,
       previous_aum.date AS previous_date,
       current_aum.aum_crore AS current_aum,
       previous_aum.aum_crore AS previous_aum,
       ROUND(current_aum.aum_crore - previous_aum.aum_crore, 2) AS absolute_change,
       ROUND(((current_aum.aum_crore - previous_aum.aum_crore) / NULLIF(previous_aum.aum_crore, 0)) * 100, 2) AS yoy_growth_pct
FROM aum_by_fund_house current_aum
JOIN aum_by_fund_house previous_aum ON current_aum.fund_house = previous_aum.fund_house
AND current_aum.date = previous_aum.date + INTERVAL '1 year'
ORDER BY current_aum.fund_house,
         current_aum.date;


SELECT fund_house,
       aum_crore,
       ROUND((aum_crore / SUM(aum_crore) OVER ()) * 100, 2) AS market_share_pct,
       RANK() OVER (
                    ORDER BY aum_crore DESC) AS aum_rank
FROM aum_by_fund_house
WHERE date =
        (SELECT MAX(date)
         FROM aum_by_fund_house)
ORDER BY aum_rank;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'category_inflows'
ORDER BY ordinal_position;


SELECT category,
       COUNT(*) AS total_months,
       MIN(month) AS first_month,
       MAX(month) AS last_month,
       ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow DESC;


SELECT category,
       MAX(net_inflow_crore) AS highest_monthly_inflow,
       MIN(net_inflow_crore) AS lowest_monthly_inflow,
       ROUND(AVG(net_inflow_crore), 2) AS average_monthly_inflow
FROM category_inflows
GROUP BY category
ORDER BY average_monthly_inflow DESC;


SELECT month,
       category,
       net_inflow_crore,
       RANK() OVER (PARTITION BY month
                    ORDER BY net_inflow_crore DESC) AS monthly_rank
FROM category_inflows
ORDER BY month,
         monthly_rank;

WITH monthly_growth AS
    (SELECT category,
            month,
            net_inflow_crore,
            LAG(net_inflow_crore) OVER (PARTITION BY category
                                        ORDER BY month) AS previous_month_inflow
     FROM category_inflows)
SELECT category,
       month,
       net_inflow_crore,
       previous_month_inflow,
       ROUND(net_inflow_crore - previous_month_inflow, 2) AS absolute_change,
       ROUND(((net_inflow_crore - previous_month_inflow) / NULLIF(previous_month_inflow, 0)) * 100, 2) AS mom_growth_pct
FROM monthly_growth
ORDER BY category,
         month;


SELECT category,
       ROUND(AVG(net_inflow_crore), 2) AS average_inflow,
       ROUND(STDDEV_POP(net_inflow_crore), 2) AS standard_deviation,
       ROUND((STDDEV_POP(net_inflow_crore) / NULLIF(AVG(net_inflow_crore), 0)) * 100, 2) AS coefficient_of_variation_pct
FROM category_inflows
GROUP BY category
ORDER BY coefficient_of_variation_pct DESC;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'investor_transactions'
ORDER BY ordinal_position;


SELECT COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       COUNT(DISTINCT amfi_code) AS unique_funds,
       MIN(transaction_date) AS first_transaction_date,
       MAX(transaction_date) AS latest_transaction_date,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(MIN(amount_inr), 2) AS minimum_transaction_amount_inr,
       ROUND(MAX(amount_inr), 2) AS maximum_transaction_amount_inr
FROM investor_transactions;


SELECT transaction_type,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_amount_inr,
       ROUND(AVG(amount_inr), 2) AS average_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY transaction_type
ORDER BY total_transactions DESC;


SELECT DATE_TRUNC('month', transaction_date)::date AS transaction_month,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr
FROM investor_transactions
GROUP BY DATE_TRUNC('month', transaction_date)
ORDER BY transaction_month;


SELECT age_group,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY age_group
ORDER BY total_transactions DESC;


SELECT gender,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY gender
ORDER BY total_transactions DESC;


SELECT state,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr
FROM investor_transactions
GROUP BY state
ORDER BY total_transaction_value_inr DESC;


SELECT city_tier,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY city_tier
ORDER BY total_transactions DESC;


SELECT payment_mode,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY payment_mode
ORDER BY total_transactions DESC;


SELECT kyc_status,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT investor_id) AS unique_investors,
       ROUND(SUM(amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(amount_inr), 2) AS average_transaction_amount_inr,
       ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS transaction_share_pct
FROM investor_transactions
GROUP BY kyc_status
ORDER BY total_transactions DESC;


SELECT fm.scheme_name,
       COUNT(*) AS total_transactions,
       COUNT(DISTINCT it.investor_id) AS unique_investors,
       ROUND(SUM(it.amount_inr), 2) AS total_transaction_value_inr,
       ROUND(AVG(it.amount_inr), 2) AS average_transaction_amount_inr
FROM investor_transactions it
JOIN fund_master fm ON it.amfi_code = fm.amfi_code
GROUP BY fm.amfi_code,
         fm.scheme_name
ORDER BY total_transaction_value_inr DESC
LIMIT 10;


SELECT index_name,
       COUNT(*) AS total_records,
       MIN(date) AS first_date,
       MAX(date) AS latest_date,
       ROUND(AVG(index_value), 2) AS average_index_value
FROM benchmark_indices
GROUP BY index_name
ORDER BY index_name;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'benchmark_indices'
ORDER BY ordinal_position;


SELECT index_name,
       COUNT(*) AS total_records,
       MIN(date) AS first_date,
       MAX(date) AS latest_date,
       ROUND(AVG(close_value), 2) AS average_close_value,
       ROUND(MIN(close_value), 2) AS minimum_close_value,
       ROUND(MAX(close_value), 2) AS maximum_close_value
FROM benchmark_indices
GROUP BY index_name
ORDER BY index_name;


SELECT column_name,
       data_type
FROM information_schema.columns
WHERE table_name = 'industry_folio_count'
ORDER BY ordinal_position;


SELECT COUNT(*) AS total_records,
       MIN(month) AS first_month,
       MAX(month) AS latest_month,
       ROUND(AVG(total_folios_crore), 2) AS avg_total_folios,
       ROUND(MAX(total_folios_crore), 2) AS highest_total_folios,
       ROUND(MIN(total_folios_crore), 2) AS lowest_total_folios,
       ROUND(AVG(equity_folios_crore), 2) AS avg_equity_folios,
       ROUND(AVG(debt_folios_crore), 2) AS avg_debt_folios,
       ROUND(AVG(hybrid_folios_crore), 2) AS avg_hybrid_folios,
       ROUND(AVG(others_folios_crore), 2) AS avg_others_folios
FROM industry_folio_count;