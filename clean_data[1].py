"""
CSV data cleaner
Takes a messy customer CSV and produces a clean, standardized version:
  - trims extra spaces
  - fixes name capitalization
  - lowercases emails
  - removes duplicate rows
  - drops rows with no name or email

Usage:
    pip install -r requirements.txt
    python clean_data.py
"""

import pandas as pd

INPUT_FILE = "messy_customers.csv"
OUTPUT_FILE = "cleaned_customers.csv"


def clean(df):
    # 1. Strip whitespace from every cell (treat all values as text)
    for col in df.columns:
        df[col] = df[col].astype(str).str.strip()

    # 2. Standardize names to Title Case
    if "name" in df.columns:
        df["name"] = df["name"].str.title()

    # 3. Lowercase emails
    if "email" in df.columns:
        df["email"] = df["email"].str.lower()

    # 4. Turn empty strings into proper missing values
    df = df.replace({"": pd.NA, "nan": pd.NA})

    # 5. Drop rows missing a name or an email
    key_cols = [c for c in ["name", "email"] if c in df.columns]
    df = df.dropna(subset=key_cols)

    # 6. Remove exact duplicate rows
    df = df.drop_duplicates()

    return df.reset_index(drop=True)


if __name__ == "__main__":
    raw = pd.read_csv(INPUT_FILE)
    print(f"Rows before cleaning: {len(raw)}")
    cleaned = clean(raw)
    cleaned.to_csv(OUTPUT_FILE, index=False)
    print(f"Rows after cleaning:  {len(cleaned)}")
    print(f"Saved cleaned data to {OUTPUT_FILE}")
