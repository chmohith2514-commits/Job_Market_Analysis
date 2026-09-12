import pandas as pd
from pathlib import Path

# Project paths
project_root = Path(__file__).resolve().parent.parent

raw_path = next(
    (p for p in (project_root / "Data").rglob("job_market_raw.csv")),
    None
)

if raw_path is None:
    raise FileNotFoundError("Raw CSV file not found!")

output_dir = project_root / "Data" / "cleaned_data"
output_dir.mkdir(parents=True, exist_ok=True)

output_path = output_dir / "job_market_cleaned.csv"

# Load data
df = pd.read_csv(raw_path)

print("Original shape:", df.shape)

# 1. Remove completely empty column
if "FIELD4" in df.columns:
    df.drop(columns=["FIELD4"], inplace=True)

# 2. Replace missing numeric values
for col in ["Rating", "Founded", "Age"]:
    if col in df.columns:
        df[col] = df[col].replace(-1, pd.NA)

# 3. Fill missing numeric values
if "Rating" in df.columns:
    df["Rating"] = df["Rating"].fillna(df["Rating"].median())

if "Founded" in df.columns:
    df["Founded"] = df["Founded"].fillna(0)

if "Age" in df.columns:
    df["Age"] = df["Age"].fillna(0)

# 4. Replace unavailable text values
df = df.replace(["-1", "na", "NA", "N/A"], "Unknown")

# 5. Remove duplicate rows
df.drop_duplicates(inplace=True)

# 6. Save cleaned dataset
df.to_csv(output_path, index=False)

print("\n========== CLEANING COMPLETE ==========")
print("Cleaned shape:", df.shape)
print("Saved to:", output_path)

print("\nRemaining missing values:")
print(df.isnull().sum().sum())