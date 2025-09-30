from extract import extract_data
from transform import transform
from load import load_data_to_postgres
from logger import setup_logger
from config import Config
from sqlalchemy import create_engine
import pandas as pd

def main():
    logger = setup_logger()
    try:
        # Step 1: Extract data from CSV
        logger.info("Step 1: Extracting data from CSV...")
        data = pd.read_csv("C:\\Users\\PranshuAgrawal\\test-gradio-app\\etl-demo-project\\HR.csv")
        logger.info(f"Extracted {len(data)} rows.")

        # Step 2: Transform - double the 'salary' column
        logger.info("Step 2: Transforming data (double the 'salary' column)...")
        data['double_salary'] = data['MonthlyIncome'] * 2
        logger.info("Transformation complete. Sample:\n" + str(data[['MonthlyIncome', 'double_salary']].head()))

        # Step 3: Load into PostgreSQL
        logger.info("Step 3: Loading data into PostgreSQL...")
        load_data_to_postgres(data, 'salary_demo')
        logger.info("Data loaded into PostgreSQL table 'salary_demo'.")

        # Step 4: Retrieve from PostgreSQL
        logger.info("Step 4: Retrieving data from PostgreSQL...")
        engine = create_engine(Config.DATABASE_URL)
        df_from_db = pd.read_sql('SELECT "MonthlyIncome",double_salary FROM salary_demo', engine)
        logger.info("Retrieved data from DB. Sample:\n" + str(df_from_db.head()))
        print(df_from_db.head())

        logger.info("ETL demo completed successfully.")
    except Exception as e:
        logger.error(f"ETL process failed: {e}")

if __name__ == "__main__":
    main()