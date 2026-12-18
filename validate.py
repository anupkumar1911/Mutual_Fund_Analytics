from pathlib import Path
import pandas as pd

# Project directories
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORTS_DIR = BASE_DIR / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("MUTUAL FUND ANALYTICS - DATA VALIDATION")
print("=" * 60)

# 1. Validate processed datasets
files = sorted(PROCESSED_DIR.glob("*.csv"))

print("\nPROCESSED DATASET CHECK")
print("-" * 50)
print("Total CSV files found:", len(files))

for file in files:
    df = pd.read_csv(file, low_memory=False)
    print(f"{file.name}: {df.shape[0]} rows, {df.shape[1]} columns")

# 2. Load fund master and NAV history
fund_file = RAW_DIR / "1788499983024-b042c300-01_fund_master.csv"
nav_file = RAW_DIR / "1788499983331-4389156d-02_nav_history.csv"

fund = pd.read_csv(fund_file, dtype={"amfi_code": "string"})
nav = pd.read_csv(nav_file, dtype={"amfi_code": "string"})

# Clean AMFI codes
fund_codes = fund["amfi_code"].str.strip()
nav_codes = nav["amfi_code"].str.strip()

fund_codes_set = set(fund_codes.dropna())
nav_codes_set = set(nav_codes.dropna())

matched = fund_codes_set & nav_codes_set
missing = fund_codes_set - nav_codes_set

# 3. Display AMFI validation
print("\nAMFI CODE VALIDATION")
print("-" * 50)
print("Fund master rows:", len(fund))
print("Unique fund master AMFI codes:", len(fund_codes_set))
print("NAV history rows:", len(nav))
print("Unique NAV history AMFI codes:", len(nav_codes_set))
print("Matched AMFI codes:", len(matched))
print("Missing AMFI codes:", len(missing))
print("Null codes in fund master:", fund_codes.isna().sum())
print("Null codes in NAV history:", nav_codes.isna().sum())

if missing:
    print("Missing codes:", sorted(missing))
else:
    print("All fund master AMFI codes exist in NAV history.")

# 4. Create data quality report
checks = [
    {
        "check": "Fund master records",
        "result": len(fund),
        "status": "INFO"
    },
    {
        "check": "Unique fund master AMFI codes",
        "result": len(fund_codes_set),
        "status": "INFO"
    },
    {
        "check": "NAV history records",
        "result": len(nav),
        "status": "INFO"
    },
    {
        "check": "Unique NAV history AMFI codes",
        "result": len(nav_codes_set),
        "status": "INFO"
    },
    {
        "check": "Matched AMFI codes",
        "result": len(matched),
        "status": "PASS" if not missing else "FAIL"
    },
    {
        "check": "Missing AMFI codes",
        "result": len(missing),
        "status": "PASS" if not missing else "FAIL"
    },
    {
        "check": "Null codes in fund master",
        "result": int(fund_codes.isna().sum()),
        "status": "PASS" if fund_codes.isna().sum() == 0 else "FAIL"
    },
    {
        "check": "Null codes in NAV history",
        "result": int(nav_codes.isna().sum()),
        "status": "PASS" if nav_codes.isna().sum() == 0 else "FAIL"
    }
]

report = pd.DataFrame(checks)

report_path = REPORTS_DIR / "data_quality_summary.csv"
report.to_csv(report_path, index=False)

print("\nDATA QUALITY REPORT")
print("-" * 50)
print(report.to_string(index=False))
print("\nReport saved to:", report_path)

print("\nDATA VALIDATION COMPLETED")