from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import logging
from etl import run_etl_process

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def schedule_etl_job(interval_minutes):
    scheduler = BackgroundScheduler()
    scheduler.add_job(run_etl_process, 'interval', minutes=interval_minutes, id='etl_job')
    scheduler.start()
    logger.info(f"Scheduled ETL job to run every {interval_minutes} minutes.")

def run_etl_process():
    logger.info(f"ETL process started at {datetime.now()}.")
    try:
        run_etl_process()  # This function should be defined in etl.py
        logger.info("ETL process completed successfully.")
    except Exception as e:
        logger.error(f"ETL process failed: {e}")

if __name__ == "__main__":
    schedule_etl_job(interval_minutes=60)  # Schedule the ETL job to run every hour