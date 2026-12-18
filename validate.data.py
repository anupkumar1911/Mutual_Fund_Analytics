from pathlib import Path
import pandas as pd

processed_dir = Path("data/processed")

files = list(processed_dir.glob("*.csv"))

print("Total CSV files found:", len(files))
print("-" * 50)

for file in sorted(files):
    df = pd.read_csv(file)
    print(f"{file.name}: {df.shape[0]} rows, {df.shape[1]} columns")

print("-" * 50)
print("DATA VALIDATION COMPLETED")