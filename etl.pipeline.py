import pandas as pd
import numpy as np
from pathlib import Path
import logging

# Setup Logging to track script execution and errors
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    filename=log_dir / "etl_execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"

)

def clean_data(input_file_path):
    print(f"Processing file: {input_file_path.name}")
    logging.info(f"Started processing: {input_file_path.name}")

    try: 
        # 1. EXTRACT: Read raw CSV data
        df = pd.read_csv(input_file_path)
        initial_row_count = len(df)

        # 2. TRANSFORM: Data Cleaning Pipeline

        # Strip whitespace from string columns
        string_col = df.select_dtypes(include=['str']).columns
        for col in string_col:
            df[col] = df[col].str.strip()

        # Clean 'customer_name': Title case and replace empty/missing names with 'unknown'
        if "customer_name" in df.columns:
            df["customer_name"] = df["customer_name"].replace(r'^\s*$', np.nan, regex=True)
            df["customer_name"] = df["customer_name"].fillna('Unknown').str.title()

        # Clean 'amount': Strip currenncy symbols ($), commas, and convert to numeric
        if "amount" in df.columns:
            df["amount"] = df["amount"].astype(str).str.replace(r'[\$,]', "", regex=True)
            df["amount"] = pd.to_numeric(df['amount'], errors='coerce')
            # Impute missing/corrupt amounts with the median value
            median_amount = df['amount'].median()
            df["amount"] = df["amount"].fillna(median_amount)

        # Standardize 'odrer_date' to a consistent YYYY-MM-DD format
        if 'order_date' in df.columns:
            df['order_date'] = pd.to_datetime(df['order_date'], format='mixed', errors='coerce')
            df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')

        # Standardize 'status' column to Title Case
        if 'status' in df.columns:
            df['status'] = df['status'].str.capitalize()

        # Drop complete duplicate rows
        df.drop_duplicates(subset=['customer_name', 'order_date', 'amount', 'status'])   

        # 3. LOAD: Save cleane data to output folder
        output_dir = Path("Data/clean")
        output_dir.mkdir(exist_ok=True, parents=True)
        output_file_path = output_dir / f"cleaned_{input_file_path.name}"

        df.to_csv(output_file_path, index=False)

        print(f"Successfully cleaned! Saved to: {output_file_path}")
        logging.info(f"Successfully processed {initial_row_count} rows. Saved to {output_file_path}")

    except Exception as e:
        print(f"Error processing {input_file_path.name}. Error: {e}")

if __name__ == "__main__":
    # Automatically process all CSV files in the raw data folder
    raw_dir = Path("Data/raw")
    csv_files = list(raw_dir.glob("*.csv"))

    if not csv_files:
        print("No CSV files found in data/raw/")
    else:
        for file in csv_files:
            clean_data(file)

