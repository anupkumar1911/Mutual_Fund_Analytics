import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "1788499983024-b042c300-01_fund_master.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("FUND MASTER EXPLORATION")
print("=" * 60)

columns = {
    "Fund Houses": "fund_house",
    "Categories": "category",
    "Subcategories": "sub_category",
    "Risk Grades": "risk_category"
}

for title, column in columns.items():
    values = sorted(df[column].dropna().unique().tolist())
    print(f"\n{title} ({len(values)} unique values):")
    for value in values:
        print("-", value)

print("\nAMFI Scheme Code Structure")
print("AMFI codes are numeric scheme identifiers.")
print("Each code identifies a mutual fund scheme or plan.")
print("The same scheme's regular and direct plans can have different codes.")

print("\nFUND MASTER EXPLORATION COMPLETED")