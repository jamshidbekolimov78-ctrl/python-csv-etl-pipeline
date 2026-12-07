# Automated Python ETL & Data-Hygiene Pipeline

A Python script that extracts messy tabular CSV exports, standardizes formatting and data types, handles missing or malformed values, logs execution history, and outputs clean CSV files.

## What It Does
- **Text & Whitespace Hygiene:** Trims leading/trailing spaces, normalizes casing, and replaces blank customer names with `Unknown`.
- **Date Standardization:** Parses mixed date formats cleanly and formats them as `YYYY-MM-DD`.
- **Numeric & Currency Cleaning:** Strips currency symbols/commas, converts values to numeric, and imputes missing/invalid amounts using the column median.
- **Deduplication & Logging:** Removes duplicate records and writes execution/error logs to `logs/etl_execution.log`.

## Setup & Usage
1. Install dependencies:
   ```bash
   pip install -r requirements.txt