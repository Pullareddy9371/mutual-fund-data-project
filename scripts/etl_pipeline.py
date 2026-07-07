from importlib.resources import files
import sqlite3
import sys
from pathlib import Path
import pandas as pd
from tqdm import tqdm

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts.data_validation import validate_data

# =====================================================
# Bluestock Mutual Fund ETL Pipeline
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DATABASE_DIR = BASE_DIR / "data" / "database"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "bluestock_mf.db"

FILES = {
    "01_fund_master.csv": "fund_master",
    "02_nav_history.csv": "nav_history",
    "03_aum_by_fund_house.csv": "aum_by_fund_house",
    "04_monthly_sip_inflow.csv": "monthly_sip_inflow",
    "05_category_inflow.csv": "category_inflow",
    "06_industry_folio_count.csv": "industry_folio_count",
    "07_scheme_performance.csv": "scheme_performance",
    "08_investor_transactions.csv": "investor_transactions",
    "09_portfolio_holdings.csv": "portfolio_holdings",
    "10_benchmark_indices.csv": "benchmark_indices",
    "nav_history_api.csv": "nav_history_api"
}


def clean_dataframe(df):
    """
    Basic cleaning function
    """

    df.columns = df.columns.str.strip()

    df.drop_duplicates(inplace=True)

    df.dropna(how="all", inplace=True)

    df.ffill(inplace=True)

    for col in df.columns:
        if "date" in col.lower():
            try:
                df[col] = pd.to_datetime(df[col], dayfirst=True, errors="coerce")
            except:
                pass

    return df


def process_files():

    conn = sqlite3.connect(DATABASE_PATH)

    total_loaded = 0

    print("=" * 60)
    print(" Bluestock Mutual Fund ETL Pipeline")
    print("=" * 60)

    for filename, table_name in tqdm(
    FILES.items(),
    desc="Processing CSV Files",
    unit="file"
):

        file_path = RAW_DIR / filename

        if not file_path.exists():
            print(f"[WARNING] File not found : {filename}")
            continue

        try:

            print(f"\nReading : {filename}")

            df = pd.read_csv(file_path)

            print(f"Rows Before Cleaning : {len(df)}")

            validate_data(df, filename)

            df = clean_dataframe(df)

            print(f"Rows After Cleaning  : {len(df)}")

            output_name = "cleaned_" + filename

            output_path = PROCESSED_DIR / output_name

            df.to_csv(output_path, index=False)

            print(f"Saved : {output_name}")

            df.to_sql(
                table_name,
                conn,
                if_exists="replace",
                index=False
            )

            print(f"Loaded into SQLite table : {table_name}")

            total_loaded += 1

        except Exception as e:
            print(f"[ERROR] {filename}")
            print(e)

    conn.close()

    print("\n" + "=" * 60)
    print(" ETL Completed Successfully")
    print("=" * 60)
    print(f"Database : {DATABASE_PATH}")
    print(f"Tables Loaded : {total_loaded}")
    print("=" * 60)


if __name__ == "__main__":
    process_files()

import logging

logging.basicConfig(
    filename="logs/project.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("ETL Pipeline Started")
logging.info("Reading CSV Files")
logging.info("Cleaning Completed")
logging.info("SQLite Database Created")
logging.info("ETL Pipeline Finished Successfully")

from config.config import (
    PROJECT_NAME,
    RAW_DATA,
    PROCESSED_DATA,
    DATABASE_PATH
)

print(PROJECT_NAME)

df = pd.read_csv(RAW_DATA / "01_fund_master.csv")
validate_data(df, "01_fund_master.csv")

conn = sqlite3.connect(DATABASE_PATH)
