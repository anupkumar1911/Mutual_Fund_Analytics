import pandas as pd
import numpy as np
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"

def find_dataset(pattern):
    matches = list(DATA_DIR.glob(pattern))
    if not matches:
        raise FileNotFoundError(f"Dataset not found: {pattern}")
    return matches[0]

def recommend_funds(risk_appetite):

    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Moderate"],
        "High": ["Moderately High", "High", "Very High"]
    }

    if risk_appetite not in risk_mapping:
        raise ValueError(
            "Risk appetite must be Low, Moderate, or High."
        )

    # Load data
    nav = pd.read_csv(find_dataset("*02_nav_history.csv"))
    funds = pd.read_csv(find_dataset("*01_fund_master.csv"))

    nav["date"] = pd.to_datetime(nav["date"])

    # Calculate daily NAV returns
    nav = nav.sort_values(["amfi_code", "date"])

    nav["daily_return"] = (
        nav.groupby("amfi_code")["nav"].pct_change()
    )

    # Calculate annualised Sharpe ratio
    risk_free_rate = 0.065
    trading_days = 252

    sharpe = (
        nav.groupby("amfi_code")["daily_return"]
        .agg(["mean", "std", "count"])
        .reset_index()
    )

    sharpe["sharpe_ratio"] = (
        (sharpe["mean"] - risk_free_rate / trading_days)
        / sharpe["std"]
    ) * np.sqrt(trading_days)

    # Merge with fund details
    results = funds.merge(
        sharpe[["amfi_code", "sharpe_ratio"]],
        on="amfi_code",
        how="inner"
    )

    # Match risk appetite
    matching = results[
        results["risk_category"].isin(
            risk_mapping[risk_appetite]
        )
    ].copy()

    # Rank by Sharpe ratio
    recommendations = (
        matching
        .sort_values("sharpe_ratio", ascending=False)
        .head(3)
    )

    return recommendations[
        [
            "scheme_name",
            "risk_category",
            "sharpe_ratio",
            "expense_ratio_pct"
        ]
    ].reset_index(drop=True)


if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDER")
    print("=" * 55)

    appetite = input(
        "Enter risk appetite (Low / Moderate / High): "
    ).strip().title()

    try:
        recommended = recommend_funds(appetite)

        print("\nTOP 3 RECOMMENDED FUNDS")
        print(recommended.to_string(index=False))

    except ValueError as error:
        print("Error:", error)