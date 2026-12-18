import pandas as pd
import numpy as np
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Create processed folder if it doesn't exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("MUTUAL FUND DATA CLEANING")
print("=" * 60)

# Read all CSV files
csv_files = list(RAW_DIR.glob("*.csv"))

print(f"\nTotal CSV files found: {len(csv_files)}")

# Process each dataset
for file in csv_files:

    print("\n" + "=" * 60)
    print(f"Processing: {file.name}")

    try:
        # Load dataset
        df = pd.read_csv(file)

        original_rows = len(df)

        # Standardize column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # Remove completely empty rows
        df = df.dropna(how="all")

        # Remove duplicate rows
        duplicates = df.duplicated().sum()
        df = df.drop_duplicates()

        # Clean text columns
        text_columns = df.select_dtypes(
            include=["object", "str"]
        ).columns

        for col in text_columns:
            df[col] = df[col].str.strip()

        # Save cleaned dataset
        output_file = PROCESSED_DIR / file.name
        df.to_csv(output_file, index=False)

        print(f"Original rows: {original_rows}")
        print(f"Duplicates removed: {duplicates}")
        print(f"Final rows: {len(df)}")
        print(f"Missing values: {df.isna().sum().sum()}")
        print(f"Saved to: {output_file}")

    except Exception as e:
        print(f"Error processing {file.name}: {e}")

print("\n" + "=" * 60)
print("DATA CLEANING PROCESS COMPLETED")
print("=" * 60)