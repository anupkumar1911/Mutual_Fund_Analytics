import requests
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Scheme codes provided in the internship assignment
SCHEMES = {
    125497: "HDFC Top 100 Direct",
    119551: "SBI Bluechip",
    120503: "ICICI Bluechip",
    118632: "Nippon Large Cap",
    119092: "Axis Bluechip",
    120841: "Kotak Bluechip"
}

all_nav_data = []

print("=" * 60)
print("MUTUAL FUND ANALYTICS - LIVE NAV FETCH")
print("=" * 60)

for scheme_code, scheme_name in SCHEMES.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    print(f"\nFetching: {scheme_name}")
    print("AMFI Scheme Code:", scheme_code)

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()
        nav_records = result.get("data", [])

        if not nav_records:
            print("WARNING: No NAV records found.")
            continue

        for record in nav_records:
            all_nav_data.append({
                "scheme_code": scheme_code,
                "scheme_name": scheme_name,
                "date": record.get("date"),
                "nav": record.get("nav")
            })

        print("Records fetched:", len(nav_records))
        print("Latest available NAV:", nav_records[0])

    except requests.exceptions.RequestException as error:
        print("API request failed:", error)

    except (ValueError, KeyError) as error:
        print("Data processing failed:", error)

# Save combined NAV data
if all_nav_data:
    nav_df = pd.DataFrame(all_nav_data)

    output_file = RAW_DIR / "live_nav_data.csv"
    nav_df.to_csv(output_file, index=False)

    print("\n" + "=" * 60)
    print("NAV FETCH SUMMARY")
    print("=" * 60)

    print("Total schemes requested:", len(SCHEMES))
    print("Schemes successfully fetched:",
          nav_df["scheme_code"].nunique())
    print("Total NAV records:", len(nav_df))
    print("Output file:", output_file)

    print("\nRecords by scheme:")
    print(nav_df.groupby("scheme_name").size())

    print("\nNAV DATA FETCH COMPLETED!")

else:
    print("\nNo NAV data was fetched. Please check the API.")