import pandas as pd

# LOAD DATASET

df = pd.read_csv("banking_synthetic_data.csv")

print("Dataset Loaded Successfully!\n")

original_rows = len(df)
original_columns = len(df.columns)

print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# CHECK MISSING VALUES

missing_before = df.isnull().sum().sum()

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# HANDLE MISSING VALUES

for col in df.select_dtypes(include=['number']):
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include=['object']):
    if not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

# REMOVE DUPLICATES

duplicates_removed = df.duplicated().sum()

df = df.drop_duplicates()

# STANDARDIZE COLUMN NAMES

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

# CONVERT AMOUNT COLUMN

if "amount" in df.columns:
    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )

# CHECK MISSING VALUES AFTER CLEANING

missing_after = df.isnull().sum().sum()

# CREATE CLEANING REPORT

report = f"""
DATA CLEANING REPORT

Original Rows: {original_rows}
Original Columns: {original_columns}

Final Rows: {len(df)}
Final Columns: {len(df.columns)}

Missing Values Before Cleaning: {missing_before}
Missing Values After Cleaning: {missing_after}

Duplicates Removed: {duplicates_removed}

Columns After Standardization:
{', '.join(df.columns)}

Cleaning Completed Successfully.
"""

# SAVE CLEANED DATASET

df.to_csv(
    "cleaned_dataset.csv",
    index=False
)

# SAVE REPORT

with open("cleaning_report.txt", "w") as file:
    file.write(report)

# DISPLAY REPORT

print(report)

print("\nFiles Saved Successfully!")
print("cleaned_dataset.csv")
print("cleaning_report.txt")