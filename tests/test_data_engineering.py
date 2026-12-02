from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data/processed/telco_clean.csv"


def test_dataset_exists():
    assert DATA_FILE.exists()


def test_dataset_has_expected_rows():
    df = pd.read_csv(DATA_FILE)
    assert len(df) == 7032


def test_dataset_has_no_missing_values():
    df = pd.read_csv(DATA_FILE)
    assert not df.isnull().any().any()


def test_churn_is_binary():
    df = pd.read_csv(DATA_FILE)
    assert set(df["Churn"].unique()) == {0, 1}


def test_customer_ids_are_unique():
    df = pd.read_csv(DATA_FILE)
    assert df["customerID"].is_unique
