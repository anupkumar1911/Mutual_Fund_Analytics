-- =====================================================
-- MUTUAL FUND ANALYTICS
-- 10 Analytical SQL Queries
-- =====================================================

-- 1. Top 10 mutual fund schemes by latest NAV
SELECT
    f.scheme_name,
    f.fund_house,
    n.nav,
    d.full_date
FROM fact_nav n
JOIN dim_fund f ON n.fund_key = f.fund_key
JOIN dim_date d ON n.date_key = d.date_key
WHERE d.full_date = (
    SELECT MAX(full_date) FROM dim_date
)
ORDER BY n.nav DESC
LIMIT 10;


-- 2. Average NAV by mutual fund scheme
SELECT
    f.scheme_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_fund f ON n.fund_key = f.fund_key
GROUP BY f.fund_key, f.scheme_name
ORDER BY average_nav DESC;


-- 3. Total investor transaction amount by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;


-- 4. Monthly SIP transaction inflows
SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(SUM(t.amount_inr), 2) AS sip_inflow_inr,
    COUNT(*) AS sip_transactions
FROM fact_transactions t
JOIN dim_date d ON t.date_key = d.date_key
WHERE t.transaction_type = 'SIP'
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 5. Top 10 mutual fund schemes by total transaction amount
SELECT
    f.scheme_name,
    f.fund_house,
    ROUND(SUM(t.amount_inr), 2) AS total_transaction_amount
FROM fact_transactions t
JOIN dim_fund f ON t.fund_key = f.fund_key
GROUP BY f.fund_key, f.scheme_name, f.fund_house
ORDER BY total_transaction_amount DESC
LIMIT 10;


-- 6. Investor transaction distribution by KYC status
SELECT
    kyc_status,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY kyc_status;


-- 7. Fund performance: top schemes by 3-year returns
SELECT
    f.scheme_name,
    f.category,
    p.return_3yr_pct,
    p.benchmark_3yr_pct,
    p.alpha,
    p.sharpe_ratio
FROM fact_performance p
JOIN dim_fund f ON p.fund_key = f.fund_key
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 8. Average expense ratio by fund category
SELECT
    f.category,
    ROUND(AVG(f.expense_ratio_pct), 2) AS average_expense_ratio_pct,
    COUNT(*) AS scheme_count
FROM dim_fund f
WHERE f.expense_ratio_pct IS NOT NULL
GROUP BY f.category
ORDER BY average_expense_ratio_pct;


-- 9. Monthly AUM by fund house
SELECT
    d.year,
    d.month,
    a.fund_house,
    ROUND(SUM(a.aum_crore), 2) AS total_aum_crore
FROM fact_aum a
JOIN dim_date d ON a.date_key = d.date_key
GROUP BY d.year, d.month, a.fund_house
ORDER BY d.year, d.month, total_aum_crore DESC;


-- 10. Investor transaction analysis by state
SELECT
    state,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount,
    ROUND(AVG(amount_inr), 2) AS average_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transaction_amount DESC;
