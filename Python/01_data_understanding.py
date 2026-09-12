import pandas as pd
from pathlib import Path

# Project root folder
project_root = Path(__file__).resolve().parent.parent

# Search for CSV inside Data folder
csv_files = list((project_root / "Data").rglob("job_market_raw.csv"))

if not csv_files:
    raise FileNotFoundError(
        "CSV file not found inside Data folder. Check the filename."
    )

file_path = csv_files[0]

print("File found:", file_path)

# Load dataset
df = pd.read_csv(file_path)

print("\n========== DATA UNDERSTANDING ==========")

print("\nShape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\n-1 Values:")
print((df == -1).sum())

print("\nFirst 5 Rows:")
print(df.head())

print("\n========== ANALYSIS COMPLETE ==========")