from sqlalchemy import create_engine
import pandas as pd
import logging
import time
from sqlalchemy.exc import SQLAlchemyError
from config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_data_to_postgres(df, table_name):
    engine = create_engine(Config.DATABASE_URL)
    
    try:
        # Attempt to load data into PostgreSQL
        df.to_sql(table_name, engine, if_exists='append', index=False)
        logger.info(f"Data loaded successfully into {table_name} table.")
    except SQLAlchemyError as e:
        logger.error(f"Error loading data into {table_name}: {e}")
        raise

def main():
    pass

if __name__ == "__main__":
    main()