from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data/raw/Telco-Customer-Churn.csv"


def ingest_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)

    print("===== DATA INGESTION REPORT =====")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")
    print(f"File: {DATA_FILE.name}")

    print("\n===== COLUMN TYPES =====")
    print(df.dtypes)

    print("\n===== FIRST 5 RECORDS =====")
    print(df.head())

    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())

    return df


if __name__ == "__main__":
    ingest_data()
