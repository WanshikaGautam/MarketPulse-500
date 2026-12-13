
import pandas as pd
from pathlib import Path
from sqlalchemy import text

from src.utils.db_connection import get_engine

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Cleaned dataset location
CSV_PATH = PROJECT_ROOT / "data" / "processed" / "nifty_500_cleaned.csv"

# Expected database columns
REQUIRED_COLUMNS = [
    "company_name",
    "symbol",
    "industry",
    "series",
    "open",
    "high",
    "low",
    "previous_close",
    "last_traded_price",
    "change",
    "daily_range",
    "change_pct",
    "intraday_range_pct"
]

def load_data():

    # 1. EXTRACT
    print("Starting data extraction...")

    df = pd.read_csv(CSV_PATH)

    print("Dataset loaded:", df.shape)

    # 2. TRANSFORM / VALIDATE
    print("\nValidating dataset...")

    missing_columns = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df["symbol"].isnull().any():
        raise ValueError("Stock symbols cannot be missing.")

    if df["symbol"].duplicated().any():
        raise ValueError("Duplicate stock symbols detected.")

    if len(df) != 501:
        raise ValueError(
            f"Expected 501 records, found {len(df)}."
        )

    df = df[REQUIRED_COLUMNS]

    print("Dataset validation successful!")

    # 3. LOAD
    print("\nLoading data into PostgreSQL...")

    engine = get_engine()

    try:
        # Replace existing snapshot atomically
        with engine.begin() as connection:

            connection.execute(
                text("TRUNCATE TABLE stocks RESTART IDENTITY")
            )

            df.to_sql(
                name="stocks",
                con=connection,
                if_exists="append",
                index=False,
                method="multi",
                chunksize=100
            )

        # 4. VERIFY
        with engine.connect() as connection:

            result = connection.execute(
                text("SELECT COUNT(*) FROM stocks")
            )

            total_records = result.scalar()

        print("\nData loaded successfully!")
        print("Total records in PostgreSQL:", total_records)

        if total_records != len(df):
            raise ValueError("Database record count mismatch!")

        print("ETL pipeline completed successfully!")

    finally:
        engine.dispose()

if __name__ == "__main__":
    load_data()