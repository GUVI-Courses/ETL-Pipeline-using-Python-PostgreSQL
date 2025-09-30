# Demo3.py: Operationalize ETL - Error Handling, Logging, Retries
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
import logging
import time
from src.config import Config

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("demo3")

# Sample DataFrame
df = pd.DataFrame({"MonthlyIncome": [1000, 2000, 3000]})

def insert_with_retry(df, table_name, max_retries=3, delay=2):
    engine = create_engine(Config.DATABASE_URL)
    attempt = 0
    while attempt < max_retries:
        try:
            logger.info(f"Attempt {attempt+1}: Inserting data into {table_name}")
            df.to_sql(table_name, engine, if_exists='append', index=False)
            logger.info("Insert successful!")
            return True
        except SQLAlchemyError as e:
            logger.error(f"DB Insert failed: {e}")
            attempt += 1
            if attempt < max_retries:
                logger.info(f"Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                logger.error("Max retries reached. Insert failed.")
                return False

if __name__ == "__main__":
    # Simulate a successful insert
    insert_with_retry(df, "demo3_table")
    # To simulate a failure, change the table name to an invalid one or stop PostgreSQL
