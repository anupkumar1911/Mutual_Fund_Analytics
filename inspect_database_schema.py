from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"

csv_files = sorted(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No processed CSV files found.")

print("=" * 70)
print("MUTUAL FUND ANALYTICS - DATABASE SCHEMA INSPECTION")
print("=" * 70)

for file in csv_files:

    df = pd.read_csv(file, low_memory=False)

    dataset_name = file.stem.split("_", 1)[-1]

    print(f"\nTABLE: {dataset_name}")
    print("-" * 70)

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumn names and data types:")

    for column in df.columns:
        print(f"{column:30} {df[column].dtype}")

    print("\nPotential key checks:")

    for column in df.columns:

        if column.lower() in [
            "amfi_code",
            "investor_id",
            "transaction_id",
            "date",
            "month",
            "fund_house",
            "scheme_name",
            "category",
            "index_name"
        ]:

            print(
                f"{column}: "
                f"Unique={df[column].nunique(dropna=False)}, "
                f"Null={df[column].isna().sum()}"
            )

print("\n" + "=" * 70)
print("DATABASE SCHEMA INSPECTION COMPLETED")
print("=" * 70)