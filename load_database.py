import pandas as pd
import os
from sqlalchemy import create_engine, text, event

PROCESSED_DIR = "data/processed"
engine = create_engine("sqlite:///bluestock_mf.db")

# Enable foreign key validation
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def load_csv(filename):
    return pd.read_csv(os.path.join(PROCESSED_DIR, filename))


# Load cleaned datasets
fund_master = load_csv(
    "1788499983024-b042c300-01_fund_master.csv"
)
nav_history = load_csv(
    "1788499983331-4389156d-02_nav_history.csv"
)
aum_data = load_csv(
    "1788499984134-b0cbf625-03_aum_by_fund_house.csv"
)
transactions = load_csv(
    "1788499980509-304c1255-08_investor_transactions.csv"
)
performance = load_csv(
    "1788499985420-bb134abf-07_scheme_performance.csv"
)


# --------------------------------------------------
# 1. LOAD FUND DIMENSION
# --------------------------------------------------

print("Loading dim_fund...")

fund_master.to_sql(
    "temp_fund", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("""
        INSERT OR IGNORE INTO dim_fund (
            amfi_code, fund_house, scheme_name, category,
            sub_category, plan, launch_date, benchmark,
            expense_ratio_pct, exit_load_pct, min_sip_amount,
            min_lumpsum_amount, fund_manager, risk_category,
            sebi_category_code
        )
        SELECT
            amfi_code, fund_house, scheme_name, category,
            sub_category, plan, launch_date, benchmark,
            expense_ratio_pct, exit_load_pct, min_sip_amount,
            min_lumpsum_amount, fund_manager, risk_category,
            sebi_category_code
        FROM temp_fund
    """))
    conn.execute(text("DROP TABLE temp_fund"))


# --------------------------------------------------
# 2. GENERATE DATE DIMENSION
# --------------------------------------------------

print("\nGenerating dim_date...")

all_dates = pd.concat([
    pd.to_datetime(nav_history["date"]),
    pd.to_datetime(aum_data["date"]),
    pd.to_datetime(transactions["transaction_date"])
]).dropna().drop_duplicates().sort_values()

date_dimension = pd.DataFrame({
    "full_date": all_dates.dt.strftime("%Y-%m-%d")
})

dates = pd.to_datetime(date_dimension["full_date"])

date_dimension["date_key"] = dates.dt.strftime("%Y%m%d").astype(int)
date_dimension["year"] = dates.dt.year
date_dimension["quarter"] = dates.dt.quarter
date_dimension["month"] = dates.dt.month
date_dimension["month_name"] = dates.dt.month_name()
date_dimension["day"] = dates.dt.day
date_dimension["day_of_week"] = dates.dt.day_name()

date_dimension = date_dimension[
    ["date_key", "full_date", "year", "quarter",
     "month", "month_name", "day", "day_of_week"]
]

date_dimension.to_sql(
    "temp_date", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("""
        INSERT OR IGNORE INTO dim_date
        SELECT * FROM temp_date
    """))
    conn.execute(text("DROP TABLE temp_date"))


# --------------------------------------------------
# 3. LOAD FACT NAV
# --------------------------------------------------

print("\nLoading fact_nav...")

nav_history.to_sql(
    "temp_nav", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM fact_nav"))

    conn.execute(text("""
        INSERT INTO fact_nav (fund_key, date_key, nav)
        SELECT
            f.fund_key,
            d.date_key,
            CAST(n.nav AS REAL)
        FROM temp_nav n
        JOIN dim_fund f
            ON CAST(n.amfi_code AS INTEGER) = f.amfi_code
        JOIN dim_date d
            ON date(n.date) = d.full_date
        WHERE n.nav IS NOT NULL
          AND CAST(n.nav AS REAL) > 0
    """))

    conn.execute(text("DROP TABLE temp_nav"))


# --------------------------------------------------
# 4. LOAD FACT AUM
# --------------------------------------------------

print("\nLoading fact_aum...")

aum_data.to_sql(
    "temp_aum", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM fact_aum"))

    conn.execute(text("""
        INSERT INTO fact_aum (
            date_key, fund_house, aum_lakh_crore,
            aum_crore, num_schemes
        )
        SELECT
            d.date_key,
            a.fund_house,
            a.aum_lakh_crore,
            a.aum_crore,
            a.num_schemes
        FROM temp_aum a
        JOIN dim_date d
            ON date(a.date) = d.full_date
    """))

    conn.execute(text("DROP TABLE temp_aum"))


# --------------------------------------------------
# 5. LOAD FACT TRANSACTIONS
# --------------------------------------------------

print("\nLoading fact_transactions...")

transactions.to_sql(
    "temp_transactions", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM fact_transactions"))

    conn.execute(text("""
        INSERT INTO fact_transactions (
            investor_id, date_key, fund_key,
            transaction_type, amount_inr, state, city,
            city_tier, age_group, gender,
            annual_income_lakh, payment_mode, kyc_status
        )
        SELECT
            t.investor_id,
            d.date_key,
            f.fund_key,
            t.transaction_type,
            t.amount_inr,
            t.state,
            t.city,
            t.city_tier,
            t.age_group,
            t.gender,
            t.annual_income_lakh,
            t.payment_mode,
            t.kyc_status
        FROM temp_transactions t
        JOIN dim_fund f
            ON CAST(t.amfi_code AS INTEGER) = f.amfi_code
        JOIN dim_date d
            ON date(t.transaction_date) = d.full_date
    """))

    conn.execute(text("DROP TABLE temp_transactions"))


# --------------------------------------------------
# 6. LOAD FACT PERFORMANCE
# --------------------------------------------------

print("\nLoading fact_performance...")

performance.to_sql(
    "temp_performance", engine, if_exists="replace", index=False
)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM fact_performance"))

    conn.execute(text("""
        INSERT INTO fact_performance (
            fund_key, return_1yr_pct, return_3yr_pct,
            return_5yr_pct, benchmark_3yr_pct, alpha, beta,
            sharpe_ratio, sortino_ratio, std_dev_ann_pct,
            max_drawdown_pct, aum_crore, expense_ratio_pct,
            morningstar_rating, risk_grade
        )
        SELECT
            f.fund_key,
            p.return_1yr_pct,
            p.return_3yr_pct,
            p.return_5yr_pct,
            p.benchmark_3yr_pct,
            p.alpha,
            p.beta,
            p.sharpe_ratio,
            p.sortino_ratio,
            p.std_dev_ann_pct,
            p.max_drawdown_pct,
            p.aum_crore,
            p.expense_ratio_pct,
            p.morningstar_rating,
            p.risk_grade
        FROM temp_performance p
        JOIN dim_fund f
            ON CAST(p.amfi_code AS INTEGER) = f.amfi_code
    """))

    conn.execute(text("DROP TABLE temp_performance"))


# --------------------------------------------------
# 7. VERIFY RECORD COUNTS
# --------------------------------------------------

print("\nDatabase loading completed.")
print("\nFinal table record counts:")

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_aum",
    "fact_transactions",
    "fact_performance"
]

with engine.connect() as conn:
    for table in tables:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        print(f"{table}: {count:,} records")

print("\nAll six tables processed successfully.")
