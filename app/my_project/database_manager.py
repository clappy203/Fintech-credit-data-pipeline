import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import (
    create_engine, MetaData, Table, Column, Integer, String, Text, Float, text, inspect
)
from sqlalchemy.orm import declarative_base

# ---------------------- Environment Setup ----------------------

load_dotenv()

DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST')
DB_PORT = os.getenv('DB_PORT')
DB_NAME = os.getenv('DB_NAME')

if not all([DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME]):
    raise ValueError("Missing one or more required environment variables.")

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOADS_DIR = os.path.join(PROJECT_DIR, 'downloaded_dataset')
EXCEL_FILES = {
    'train': os.path.join(DOWNLOADS_DIR, 'loan-train.csv'),
    'test': os.path.join(DOWNLOADS_DIR, 'loan-test.csv')
}

Base = declarative_base()
metadata = MetaData()

# ---------------------- Database Initialization ----------------------

def ensure_database_exists():
    """Creates the target database if it doesn't already exist."""
    engine_server = create_engine(
        f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/postgres',
        isolation_level='AUTOCOMMIT'
    )
    with engine_server.connect() as conn:
        result = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :dbname"),
            {"dbname": DB_NAME}
        )
        if not result.fetchone():
            conn.execute(text(f'CREATE DATABASE "{DB_NAME}"'))
            print(f"Database '{DB_NAME}' created.")
        else:
            print(f"Database '{DB_NAME}' already exists.")

# ---------------------- Schema and Data Ingestion ----------------------

def infer_sqlalchemy_type(col_name, value):
    """Conditionally infer column type based on the column name."""
    if col_name.lower() in ["loan_id", "loan_status"]:
        return Text # Special case: loan_id is a string of max 50 chars
    if col_name != "loan_id" and any(keyword in col_name for keyword in ["loan", "income"]):
        return Integer  # If column name contains "loan" or "income", use Integer type
    elif isinstance(value, float):
        return Float
    return Text  # Default to String type

def create_dynamic_table(table_name, df):
    columns = [Column('id', Integer, primary_key=True, autoincrement=True)]
    
    for col in df.columns:
        col_lower = col.lower()
        sample_value = df[col].dropna().iloc[0] if not df[col].dropna().empty else ''
        col_type = infer_sqlalchemy_type(col_lower, sample_value)
        columns.append(Column(col, col_type))
    return Table(table_name, metadata, *columns)

def create_tables_and_insert_data(engine):
    """Create tables from Excel files and insert data if tables don't already exist."""
    inspector = inspect(engine)
    dataframes = {}

    for name, path in EXCEL_FILES.items():
        if not os.path.exists(path):
            print(f"File '{path}' not found.")
            continue

        if name in inspector.get_table_names():
            print(f"Table '{name}' already exists. Skipping creation and insertion.")
            continue

        df = pd.read_csv(path, dtype={"Loan_ID": str})  # Ensure Loan_ID is treated as a string
        df.columns = [
            col.strip().replace(" ", "_").replace("-", "_").replace("/", "_").lower()
            for col in df.columns
        ]

        # Ensure correct data types for each column
        for col in df.columns:
            col_lower = col.lower()
            if col_lower not in ["loan_id", "loan_status"] and ("loan" in col_lower or "income" in col_lower):
                df[col] = pd.to_numeric(df[col], errors='coerce', downcast='integer')  # Convert to integers
            else:
                df[col] = df[col].astype(str)  # Ensure non-numeric columns are treated as strings

        dataframes[name] = df
        table = create_dynamic_table(name, df)
        table.create(bind=engine)
        print(f"Table '{name}' created.")

    # Insert data
    for name, df in dataframes.items():
        try:
            with engine.begin() as conn:
                df.to_sql(name, con=conn, if_exists='append', index=False, method='multi')
                print(f"Inserted {len(df)} rows into '{name}' table.")
        except Exception as e:
            print(f"Failed to insert into '{name}': {e}")
        else:
            print(f"Sample of '{name}':\n{df.head()}\n")




