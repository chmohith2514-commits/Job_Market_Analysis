import pandas as pd
from pathlib import Path

# Project path
project_root = Path(__file__).resolve().parent.parent

# Load cleaned data
file_path = project_root / "Data" / "cleaned_data" / "job_market_cleaned.csv"

df = pd.read_csv(file_path)

print("========== EDA ANALYSIS ==========")

print("\nDataset Shape:", df.shape)

# 1. Top Job Titles
print("\nTop 10 Job Titles:")
print(df["job_title_sim"].value_counts().head(10))

# 2. Top Locations
print("\nTop 10 Job Locations:")
print(df["Location"].value_counts().head(10))

# 3. Top Companies
print("\nTop 10 Companies:")
print(df["Company_Name"].value_counts().head(10))

# 4. Top Industries
print("\nTop 10 Industries:")
print(df["Industry"].value_counts().head(10))

# 5. Salary Analysis
print("\nAverage Salary by Job Title:")
print(
    df.groupby("job_title_sim")["Avg_SalaryK"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

# 6. Salary by Education
print("\nAverage Salary by Degree:")
print(df.groupby("Degree")["Avg_SalaryK"].mean())

# 7. Seniority Analysis
print("\nJobs by Seniority:")
print(df["seniority_by_title"].value_counts())

print("\n========== EDA COMPLETE ==========")