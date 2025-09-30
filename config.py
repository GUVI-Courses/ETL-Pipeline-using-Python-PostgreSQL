from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    HOST = "localhost"
    PORT = 5432
    USER = "postgres"
    PASSWORD = "abcd1234"
    DBNAME = "postgres"
    DATABASE_URL = f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}"
    RETRY_COUNT = 3
    LOG_LEVEL = "INFO"
    SCHEDULE_INTERVAL = "daily"  # Options: 'hourly', 'daily', etc.
    API_KEY = "dummy_key"  # Example for any API key needed
    TIMEOUT = 30  # Timeout for API requests or database connections

    @staticmethod
    def validate():
        if not Config.DATABASE_URL:
            raise ValueError("DATABASE_URL is not set.")
        if not Config.API_KEY:
            raise ValueError("API_KEY is not set.")