"""
Week 4 - Data Visualization & Capstone Project
Run: pip install pandas openpyxl
     python week4_analysis.py
Input: Sample_data.xlsx
Outputs: cleaned_sales_data.csv and analysis CSV files
"""
import pandas as pd
from pathlib import Path

DATA_FILE = Path("Sample_data.xlsx")
df = pd.read_excel(DATA_FILE)
df.columns = df.columns.str.strip()

print("Initial shape:", df.shape)
print("\nMissing values before cleaning:\n", df.isna().sum())
print("\nDuplicate rows before cleaning:", df.duplicated().sum())

# Handle missing Discount Band values with a clear category
df["Discount Band"] = df["Discount Band"].fillna("Not Specified")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.drop_duplicates()

df.to_csv("cleaned_sales_data.csv", index=False)
print("\nCleaned shape:", df.shape)
print("Missing values after cleaning:\n", df.isna().sum())
print("Duplicate rows after cleaning:", df.duplicated().sum())

# Business analysis
analyses = {
    "kpi_summary.csv": pd.DataFrame({
        "Metric": ["Total Records", "Total Sales", "Total Profit", "Total Units Sold", "Average Sales per Record"],
        "Value": [len(df), df["Sales"].sum(), df["Profit"].sum(),
                  df["Units Sold"].sum(), df["Sales"].mean()]
    }),
    "sales_by_country.csv": df.groupby("Country", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False),
    "profit_by_product.csv": df.groupby("Product", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False),
    "sales_by_segment.csv": df.groupby("Segment", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False),
    "sales_by_year.csv": df.groupby("Year", as_index=False)["Sales"].sum().sort_values("Year"),
    "discount_band_analysis.csv": df.groupby("Discount Band", as_index=False).agg(
        Total_Sales=("Sales", "sum"), Total_Profit=("Profit", "sum"), Records=("Discount Band", "size")
    ).sort_values("Total_Sales", ascending=False),
    "monthly_sales.csv": df.groupby(["Year", "Month Number", "Month Name"], as_index=False)["Sales"].sum()
        .sort_values(["Year", "Month Number"])
}
for filename, result in analyses.items():
    result.to_csv(filename, index=False)
    print(f"Created {filename}")

print("\nTop country by sales:\n", analyses["sales_by_country.csv"].head(1))
print("\nTop product by profit:\n", analyses["profit_by_product.csv"].head(1))
print("\nTop segment by sales:\n", analyses["sales_by_segment.csv"].head(1))
