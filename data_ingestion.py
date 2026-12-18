import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt
import requests 
import scipy
import sqlalchemy

from pathlib import Path

print("MUTUAL FUND ANALYTICS PROJECT")
print("=" * 60)

print("Python environment is working ..")
print("Pandas version:", pd.__version__)
print("NumPy version:", np.__version__)
print("SciPy version:", scipy.__version__)

print("All major libraries imported Successfully ")


# 2. PROJECT DIRECTORIES

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
print("\nRaw data folder:", RAW_DIR) 

# FIND CSV DATASETS

csv_files = sorted(RAW_DIR.glob("*.csv"))
print("\nTotal CSV files found:",len(csv_files))

# DATASET INSPECTION

for file in csv_files:
    print("\n" + "=" * 60)
    print("FILE NAME:",file.name)

    try:
        df = pd.read_csv(file, low_memory=False)

        print("\nDataset shape:")
        print(df .shape)

        print("\nColumn names:")
        print(df .columns.tolist())

        print("\nData types:")
        print(df .dtypes)

        print("\nFirst five records:")
        print(df .head())
        
        print("\nMissing values:")
        print(df .isnull().sum())

        print("\nDuplicate records:")
        print(df.duplicated().sum())

        print("\nStatistical summary:")
        print(df.describe(include="all"))

    except Exception as error:

        print("Error reading dataset:", error)


print("\n" + "=" * 60)
print("DATA INGESTION AND INSPECTION COMPLETED!")