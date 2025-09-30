# Demo4.py: Scheduling ETL Jobs & Incremental Loads
import pandas as pd
from sqlalchemy import create_engine
from src.config import Config
import time
import threading

# --- Simple Scheduler to run ETL every X seconds (demo: 60s) ---
def etl_job():
    print("Running ETL job...")
    # Simulate extract
    df = pd.read_csv("HR.csv")
    # Simulate transform
    df['DoubleMonthlyIncome'] = df['MonthlyIncome'] * 2
    # Simulate load
    engine = create_engine(Config.DATABASE_URL)
    df[['MonthlyIncome', 'DoubleMonthlyIncome']].to_sql('demo4_table', engine, if_exists='replace', index=False)
    print("ETL job complete.")
    # --- Partial refresh vs full reload demo ---
    # Compare row counts
    db_count = pd.read_sql('SELECT COUNT(*) FROM demo4_table', engine).iloc[0,0]
    csv_count = len(df)
    print(f"CSV rows: {csv_count}, DB rows: {db_count}")
    if db_count == csv_count:
        print("Row counts match (full reload or up-to-date partial refresh).")
    else:
        print("Row counts do not match! Possible partial/incremental load needed.")

def schedule_etl(interval_sec=60):
    def job_loop():
        while True:
            etl_job()
            time.sleep(interval_sec)
    t = threading.Thread(target=job_loop, daemon=True)
    t.start()

if __name__ == "__main__":
    print("Starting ETL scheduler (runs every 5 seconds, press Ctrl+C to stop)...")
    schedule_etl(5)
    # Keep main thread alive
    while True:
        time.sleep(10)
