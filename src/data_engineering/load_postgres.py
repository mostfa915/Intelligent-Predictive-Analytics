from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import (
    Column,
    Integer,
    MetaData,
    Numeric,
    SmallInteger,
    String,
    Table,
    create_engine,
    delete,
    func,
    select,
)
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[2]

load_dotenv(ROOT / ".env")

import os

DATA_FILE = ROOT / "data/processed/telco_clean.csv"

required_env = [
    "POSTGRES_USER",
    "POSTGRES_PASSWORD",
    "POSTGRES_DB",
]

missing = [key for key in required_env if not os.getenv(key)]
if missing:
    raise RuntimeError(f"Missing environment variables: {missing}")

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host="127.0.0.1",
    port=int(os.getenv("POSTGRES_PORT", "5432")),
    database=os.environ["POSTGRES_DB"],
)

engine = create_engine(database_url, pool_pre_ping=True)

metadata = MetaData()

customers = Table(
    "customers",
    metadata,
    Column("customerID", String(20), primary_key=True),
    Column("gender", String(10)),
    Column("SeniorCitizen", Integer),
    Column("Partner", String(5)),
    Column("Dependents", String(5)),
    Column("tenure", Integer),
    Column("PhoneService", String(5)),
    Column("MultipleLines", String(20)),
    Column("InternetService", String(20)),
    Column("OnlineSecurity", String(20)),
    Column("OnlineBackup", String(20)),
    Column("DeviceProtection", String(20)),
    Column("TechSupport", String(20)),
    Column("StreamingTV", String(20)),
    Column("StreamingMovies", String(20)),
    Column("Contract", String(30)),
    Column("PaperlessBilling", String(5)),
    Column("PaymentMethod", String(50)),
    Column("MonthlyCharges", Numeric(10, 2)),
    Column("TotalCharges", Numeric(10, 2)),
    Column("Churn", SmallInteger),
)


def load_customers():
    if not DATA_FILE.exists():
        raise FileNotFoundError(DATA_FILE)

    df = pd.read_csv(DATA_FILE)

    records = df.to_dict(orient="records")

    metadata.create_all(engine)

    with engine.begin() as connection:
        connection.execute(delete(customers))
        connection.execute(customers.insert(), records)

        total = connection.execute(
            select(func.count()).select_from(customers)
        ).scalar_one()

        churned = connection.execute(
            select(func.count())
            .select_from(customers)
            .where(customers.c.Churn == 1)
        ).scalar_one()

    print("===== POSTGRESQL LOAD REPORT =====")
    print(f"Source records: {len(df)}")
    print(f"Inserted records: {total}")
    print(f"Churned customers: {churned}")
    print(f"Active customers: {total - churned}")
    print("Table: customers")


if __name__ == "__main__":
    load_customers()
    engine.dispose()
