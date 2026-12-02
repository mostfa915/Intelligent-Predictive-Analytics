from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

RAW_FILE = ROOT / "data/raw/Telco-Customer-Churn.csv"
PROCESSED_DIR = ROOT / "data/processed"
OUTPUT_FILE = PROCESSED_DIR / "telco_clean.csv"


def clean_data() -> pd.DataFrame:
    df = pd.read_csv(RAW_FILE)

    # Remove unnecessary whitespace
    df.columns = df.columns.str.strip()

    # Convert TotalCharges to numeric
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"].astype(str).str.strip(),
        errors="coerce"
    )

    # Remove duplicate customer records
    df = df.drop_duplicates(subset=["customerID"])

    # Handle missing values
    missing_before = df.isnull().sum().sum()
    df = df.dropna(subset=["TotalCharges"])

    # Validate target variable
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

    if df["Churn"].isnull().any():
        raise ValueError("Unexpected values found in Churn")

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False)

    print("===== DATA CLEANING REPORT =====")
    print(f"Original rows: 7043")
    print(f"Cleaned rows: {len(df)}")
    print(f"Duplicates remaining: {df['customerID'].duplicated().sum()}")
    print(f"Missing values before cleaning: {missing_before}")
    print(f"Missing values after cleaning: {df.isnull().sum().sum()}")
    print(f"TotalCharges type: {df['TotalCharges'].dtype}")
    print(f"Churn distribution:\n{df['Churn'].value_counts()}")
    print(f"Output: {OUTPUT_FILE}")

    return df


if __name__ == "__main__":
    clean_data()
