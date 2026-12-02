from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA_FILE = ROOT / "data/processed/telco_clean.csv"


def validate_data() -> None:
    df = pd.read_csv(DATA_FILE)

    checks = {
        "Dataset not empty": len(df) > 0,
        "Expected 21 columns": len(df.columns) == 21,
        "No missing values": not df.isnull().any().any(),
        "No duplicate customers": not df["customerID"].duplicated().any(),
        "Valid Churn values": set(df["Churn"].unique()) <= {0, 1},
        "TotalCharges numeric": pd.api.types.is_numeric_dtype(df["TotalCharges"]),
        "Valid customer tenure": df["tenure"].between(0, 72).all(),
        "Valid monthly charges": (df["MonthlyCharges"] >= 0).all(),
    }

    print("===== DATA QUALITY REPORT =====")

    for name, result in checks.items():
        print(f"[{'PASS' if result else 'FAIL'}] {name}")

    if not all(checks.values()):
        raise ValueError("Data validation failed")

    print("\nAll data quality checks passed!")


if __name__ == "__main__":
    validate_data()
