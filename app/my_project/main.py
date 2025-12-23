from kaggle_data import list_and_select_dataset
from database_manager import create_engine, create_tables_and_insert_data, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME

# ---------------------- Main Entry Point ----------------------
if __name__ == "__main__":
    # Download the dataset from Kaggle
    list_and_select_dataset("loan-eligible-dataset")

    #ensure_database_exists()
    engine = create_engine(
        f'postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}'
    )

    #Create tables and insert data into the database
    create_tables_and_insert_data(engine)