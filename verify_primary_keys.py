from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

def load_dataset(keyword):
    files = list(DATA_DIR.glob(f"*_{keyword}.csv"))

    if not files:
        raise FileNotFoundError(f"Dataset not found: {keyword}")

    return pd.read_csv(files[0], low_memory=False)


# Load all relevant datasets
datasets = {
    "fund_master": load_dataset("fund_master"),
    "investor_transactions": load_dataset("investor_transactions"),
    "portfolio_holdings": load_dataset("portfolio_holdings"),
    "benchmark_indices": load_dataset("benchmark_indices"),
    "nav_history": load_dataset("nav_history"),
    "aum_by_fund_house": load_dataset("aum_by_fund_house"),
    "monthly_sip_inflows": load_dataset("monthly_sip_inflows"),
    "category_inflows": load_dataset("category_inflows"),
    "industry_folio_count": load_dataset("industry_folio_count"),
    "scheme_performance": load_dataset("scheme_performance")
}

# Candidate primary keys
candidate_keys = {
    "fund_master": ["amfi_code"],
    "nav_history": ["amfi_code", "date"],
    "portfolio_holdings": [
        "amfi_code", "stock_symbol", "portfolio_date"
    ],
    "benchmark_indices": ["date", "index_name"],
    "aum_by_fund_house": ["date", "fund_house"],
    "monthly_sip_inflows": ["month"],
    "category_inflows": ["month", "category"],
    "industry_folio_count": ["month"],
    "scheme_performance": ["amfi_code"]
}

print("=" * 70)
print("PRIMARY KEY VALIDATION")
print("=" * 70)

for table, columns in candidate_keys.items():

    df = datasets[table]

    duplicate_count = df.duplicated(
        subset=columns
    ).sum()

    null_count = df[columns].isnull().any(axis=1).sum()

    print(f"\nTable: {table}")
    print("Candidate key:", columns)
    print("Duplicate combinations:", duplicate_count)
    print("Rows containing NULL in key:", null_count)

    if duplicate_count == 0 and null_count == 0:
        print("Result: Candidate key is valid.")
    else:
        print("Result: Candidate key needs investigation.")


# Investor transaction investigation
df = datasets["investor_transactions"]

print("\n" + "=" * 70)
print("INVESTOR TRANSACTION ID INVESTIGATION")
print("=" * 70)

print("Total transaction records:", len(df))
print("Unique investors:", df["investor_id"].nunique())

transaction_columns = [
    "investor_id",
    "transaction_date",
    "amfi_code",
    "transaction_type",
    "amount_inr"
]

print(
    "Duplicate transaction combinations:",
    df.duplicated(subset=transaction_columns).sum()
)

# Foreign key validation
print("\n" + "=" * 70)
print("AMFI CODE RELATIONSHIP VALIDATION")
print("=" * 70)

master_codes = set(datasets["fund_master"]["amfi_code"])

related_tables = [
    "investor_transactions",
    "portfolio_holdings",
    "nav_history",
    "scheme_performance"
]

for table in related_tables:

    codes = set(datasets[table]["amfi_code"])

    unmatched = codes - master_codes

    print(f"\n{table}")
    print("Unique AMFI codes:", len(codes))
    print("Unmatched AMFI codes:", len(unmatched))

    if unmatched:
        print("Unmatched values:", sorted(unmatched))
    else:
        print("All AMFI codes match fund_master.")


print("\n" + "=" * 70)
print("PRIMARY KEY VALIDATION COMPLETED")
print("=" * 70)