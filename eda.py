# ============================================================
# MUTUAL FUND ANALYTICS PROJECT
# EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------------------------
# 1. PROJECT CONFIGURATION
# ------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"
CHART_DIR = REPORT_DIR / "charts"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

print("=" * 65)
print("       MUTUAL FUND ANALYTICS - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

# ------------------------------------------------------------
# 2. LOAD ALL DATASETS
# ------------------------------------------------------------

datasets = {}

csv_files = sorted(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(
        f"No CSV files found in {DATA_DIR}"
    )

for file in csv_files:

    dataset_name = file.stem.split("_", 1)[-1]

    df = pd.read_csv(file, low_memory=False)

    datasets[dataset_name] = df

    print(
        f"Loaded: {dataset_name} | "
        f"Rows: {df.shape[0]} | "
        f"Columns: {df.shape[1]}"
    )

print("\nTotal datasets loaded:", len(datasets))


# ------------------------------------------------------------
# 3. DATA QUALITY ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                  DATA QUALITY ANALYSIS")
print("=" * 65)

quality_results = []
column_quality_results = []

for name, df in datasets.items():

    quality_results.append({
        "dataset": name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    })

    for column in df.columns:

        column_quality_results.append({
            "dataset": name,
            "column": column,
            "missing_values": int(df[column].isnull().sum()),
            "missing_percentage": round(
                df[column].isnull().mean() * 100, 2
            )
        })

quality_df = pd.DataFrame(quality_results)

column_quality_df = pd.DataFrame(column_quality_results)

print(quality_df.to_string(index=False))

quality_df.to_csv(
    REPORT_DIR / "data_quality_report.csv",
    index=False
)

column_quality_df.to_csv(
    REPORT_DIR / "column_quality_report.csv",
    index=False
)


# ------------------------------------------------------------
# 4. DESCRIPTIVE STATISTICS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                  DESCRIPTIVE STATISTICS")
print("=" * 65)

for name, df in datasets.items():

    numeric_df = df.select_dtypes(include=np.number)

    if not numeric_df.empty:

        statistics = numeric_df.describe().round(2)

        statistics.to_csv(
            REPORT_DIR / f"{name}_statistics.csv"
        )

        print(f"\nStatistics: {name}")
        print(statistics)


# ------------------------------------------------------------
# 5. INVESTOR TRANSACTION ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("               INVESTOR TRANSACTION ANALYSIS")
print("=" * 65)

investor_key = next(
    (k for k in datasets if "investor_transactions" in k),
    None
)

if investor_key:

    df = datasets[investor_key].copy()

    if "transaction_type" in df.columns:

        transaction_counts = (
            df["transaction_type"].value_counts()
        )

        print("\nTransaction Type Distribution:")
        print(transaction_counts)

        transaction_counts.to_csv(
            REPORT_DIR / "transaction_type_distribution.csv"
        )

        plt.figure(figsize=(9, 5))

        sns.barplot(
            x=transaction_counts.index,
            y=transaction_counts.values
        )

        plt.title("Investor Transaction Type Distribution")
        plt.xlabel("Transaction Type")
        plt.ylabel("Number of Transactions")

        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "transaction_type_distribution.png"
        )

        plt.close()

    if "amount_inr" in df.columns:

        total_amount = df["amount_inr"].sum()

        print("\nTotal Transaction Amount:")
        print(f"INR {total_amount:,.2f}")

        print(
            "Total Transaction Amount in Crores:",
            round(total_amount / 10000000, 2)
        )

        plt.figure(figsize=(10, 5))

        sns.histplot(
            data=df,
            x="amount_inr",
            bins=40,
            kde=True
        )

        plt.title("Distribution of Investor Transaction Amounts")
        plt.xlabel("Transaction Amount (INR)")
        plt.ylabel("Frequency")

        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "transaction_amount_distribution.png"
        )

        plt.close()

    if "age_group" in df.columns:

        age_distribution = df["age_group"].value_counts()

        age_distribution.to_csv(
            REPORT_DIR / "investor_age_distribution.csv"
        )


# ------------------------------------------------------------
# 6. FUND HOUSE AUM ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                  FUND HOUSE AUM ANALYSIS")
print("=" * 65)

aum_key = next(
    (k for k in datasets if "aum_by_fund_house" in k),
    None
)

if aum_key:

    df = datasets[aum_key].copy()

    if {"date", "fund_house", "aum_crore"}.issubset(df.columns):

        df["date"] = pd.to_datetime(
            df["date"], errors="coerce"
        )

        latest_date = df["date"].max()

        latest_aum = df[df["date"] == latest_date].copy()

        latest_aum = latest_aum.sort_values(
            "aum_crore", ascending=False
        )

        print("\nLatest AUM by Fund House:")
        print(
            latest_aum[
                ["fund_house", "aum_crore"]
            ].to_string(index=False)
        )

        latest_aum.to_csv(
            REPORT_DIR / "latest_fund_house_aum.csv",
            index=False
        )

        plt.figure(figsize=(12, 6))

        sns.barplot(
            data=latest_aum,
            x="aum_crore",
            y="fund_house"
        )

        plt.title("Latest AUM by Fund House")
        plt.xlabel("AUM (Crore INR)")
        plt.ylabel("Fund House")

        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "fund_house_aum.png"
        )

        plt.close()

    else:

        print("Required AUM columns not available.")


# ------------------------------------------------------------
# 7. MONTHLY SIP INFLOW ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                 MONTHLY SIP INFLOW ANALYSIS")
print("=" * 65)

sip_key = next(
    (k for k in datasets if "monthly_sip_inflows" in k),
    None
)

if sip_key:

    df = datasets[sip_key].copy()

    if {"month", "sip_inflow_crore"}.issubset(df.columns):

        df["month"] = pd.to_datetime(
            df["month"], errors="coerce"
        )

        df = df.sort_values("month").reset_index(drop=True)

        # Check whether the monthly records are continuous.

        monthly_periods = df["month"].dt.to_period("M")

        continuous_months = (
            monthly_periods.notna().all()
            and monthly_periods.is_unique
            and len(monthly_periods) > 0
            and (
                monthly_periods.max().ordinal
                - monthly_periods.min().ordinal
                + 1
                == len(monthly_periods)
            )
        )

        print("\nTotal SIP Inflow:")
        print(
            f"INR {df['sip_inflow_crore'].sum():,.2f} crore"
        )

        print("\nAverage Monthly SIP Inflow:")
        print(
            f"INR {df['sip_inflow_crore'].mean():,.2f} crore"
        )

        # Recalculate YoY only when monthly observations
        # are continuous and unique.

        if continuous_months:

            calculated_yoy = (
                df["sip_inflow_crore"].pct_change(
                    periods=12,
                    fill_method=None
                ) * 100
            )

            if "yoy_growth_pct" in df.columns:

                original_missing = (
                    df["yoy_growth_pct"].isna().sum()
                )

                print(
                    "\nOriginal missing YoY values:",
                    original_missing
                )

            df["calculated_yoy_growth_pct"] = calculated_yoy

            print(
                "\nCalculated YoY Growth:"
            )

            print(
                df[
                    ["month", "sip_inflow_crore",
                     "calculated_yoy_growth_pct"]
                ].to_string(index=False)
            )

            print(
                "\nMissing calculated YoY values:",
                df["calculated_yoy_growth_pct"].isna().sum()
            )

            # Save a separate analysis copy.
            # The original processed CSV is not overwritten.

            df.to_csv(
                REPORT_DIR /
                "monthly_sip_inflows_analysis.csv",
                index=False
            )

        else:

            print(
                "\nWARNING: Monthly records are missing, "
                "duplicated or invalid."
            )

            print(
                "YoY growth was not recalculated."
            )

        # SIP inflow trend chart.

        plt.figure(figsize=(12, 5))

        sns.lineplot(
            data=df,
            x="month",
            y="sip_inflow_crore",
            marker="o"
        )

        plt.title("Monthly SIP Inflow Trend")
        plt.xlabel("Month")
        plt.ylabel("SIP Inflow (Crore INR)")

        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "monthly_sip_inflow_trend.png"
        )

        plt.close()

        # SIP AUM trend chart.

        if "sip_aum_lakh_crore" in df.columns:

            plt.figure(figsize=(12, 5))

            sns.lineplot(
                data=df,
                x="month",
                y="sip_aum_lakh_crore",
                marker="o"
            )

            plt.title("Monthly SIP AUM Trend")
            plt.xlabel("Month")
            plt.ylabel("SIP AUM (Lakh Crore INR)")

            plt.xticks(rotation=45)
            plt.tight_layout()

            plt.savefig(
                CHART_DIR / "monthly_sip_aum_trend.png"
            )

            plt.close()


# ------------------------------------------------------------
# 8. SCHEME PERFORMANCE ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                 SCHEME PERFORMANCE ANALYSIS")
print("=" * 65)

performance_key = next(
    (k for k in datasets if "scheme_performance" in k),
    None
)

if performance_key:

    df = datasets[performance_key].copy()

    if "return_3yr_pct" in df.columns:

        top_schemes = df.sort_values(
            "return_3yr_pct",
            ascending=False
        ).head(10)

        print("\nTop 10 Schemes by 3-Year Returns:")
        print(
            top_schemes[
                ["scheme_name", "fund_house", "return_3yr_pct"]
            ].to_string(index=False)
        )

        top_schemes.to_csv(
            REPORT_DIR / "top_10_schemes_3yr_returns.csv",
            index=False
        )

        plt.figure(figsize=(12, 7))

        sns.barplot(
            data=top_schemes,
            x="return_3yr_pct",
            y="scheme_name"
        )

        plt.title("Top 10 Mutual Fund Schemes by 3-Year Returns")
        plt.xlabel("3-Year Return (%)")
        plt.ylabel("Scheme")

        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "top_10_schemes_3yr_returns.png"
        )

        plt.close()

    if "sharpe_ratio" in df.columns:

        top_sharpe = df.nlargest(
            10, "sharpe_ratio"
        )

        top_sharpe.to_csv(
            REPORT_DIR / "top_10_schemes_sharpe_ratio.csv",
            index=False
        )

    if "alpha" in df.columns:

        top_alpha = df.nlargest(
            10, "alpha"
        )

        top_alpha.to_csv(
            REPORT_DIR / "top_10_schemes_alpha.csv",
            index=False
        )


# ------------------------------------------------------------
# 9. NAV HISTORY ANALYSIS
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                    NAV HISTORY ANALYSIS")
print("=" * 65)

nav_key = next(
    (k for k in datasets if "nav_history" in k),
    None
)

if nav_key:

    df = datasets[nav_key].copy()

    if {"amfi_code", "date", "nav"}.issubset(df.columns):

        df["date"] = pd.to_datetime(
            df["date"], errors="coerce"
        )

        df = df.dropna(
            subset=["date", "nav", "amfi_code"]
        )

        print("\nNAV Dataset Information:")
        print("Total valid NAV records:", len(df))
        print("Unique schemes:", df["amfi_code"].nunique())

        print("Date range:")
        print(df["date"].min(), "to", df["date"].max())

        # Calculate historical returns for each scheme.

        df = df.sort_values(
            ["amfi_code", "date"]
        )

        first_nav = df.groupby("amfi_code").first()["nav"]
        last_nav = df.groupby("amfi_code").last()["nav"]

        nav_returns = (
            (last_nav / first_nav - 1) * 100
        ).rename("period_return_pct").reset_index()

        nav_returns = nav_returns.sort_values(
            "period_return_pct", ascending=False
        )

        print("\nTop 10 Schemes by Period NAV Return:")
        print(nav_returns.head(10).to_string(index=False))

        nav_returns.to_csv(
            REPORT_DIR / "nav_period_returns.csv",
            index=False
        )

        # Plot NAV trend for one scheme with the most records.
        # This is an illustrative scheme, not a fund ranking.

        selected_scheme = (
            df["amfi_code"].value_counts().idxmax()
        )

        selected_nav = df[
            df["amfi_code"] == selected_scheme
        ].sort_values("date")

        plt.figure(figsize=(12, 5))

        sns.lineplot(
            data=selected_nav,
            x="date",
            y="nav"
        )

        plt.title(
            f"NAV Historical Trend - AMFI Code {selected_scheme}"
        )

        plt.xlabel("Date")
        plt.ylabel("NAV")

        plt.tight_layout()

        plt.savefig(
            CHART_DIR / "sample_scheme_nav_trend.png"
        )

        plt.close()


# ------------------------------------------------------------
# 10. DATASET SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("                    DATASET SUMMARY")
print("=" * 65)

summary = []

for name, df in datasets.items():

    summary.append({
        "dataset": name,
        "rows": df.shape[0],
        "columns": df.shape[1],
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        )
    })

summary_df = pd.DataFrame(summary)

print(summary_df.to_string(index=False))

summary_df.to_csv(
    REPORT_DIR / "dataset_summary.csv",
    index=False
)


# ------------------------------------------------------------
# 11. FINAL REPORT
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("          EXPLORATORY DATA ANALYSIS COMPLETED")
print("=" * 65)

print("\nDatasets analyzed:", len(datasets))

print("\nReports saved in:")
print(REPORT_DIR)

print("\nCharts saved in:")
print(CHART_DIR)

print("\nAll EDA operations completed successfully.")
print("=" * 65)