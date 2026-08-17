# CSV Data Cleaner

A Python script that turns a messy spreadsheet into clean, consistent data using **pandas**.
Perfect for contact lists, exports, and any CSV full of duplicates and formatting issues.

## What it does
- Trims extra spaces from every cell
- Standardizes names to Title Case
- Lowercases all emails
- Removes duplicate rows
- Drops rows missing a name or email

## How to run
```bash
pip install -r requirements.txt
python clean_data.py
```

## Demo files
- `messy_customers.csv` — intentionally messy sample input
- Run the script to generate `cleaned_customers.csv`

## Need something similar?
Works on any CSV or Excel file with your own rules (deduplication, formatting, merging).
Send me your file and tell me what "clean" means for you.
