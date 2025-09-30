import logging
import os

def setup_logger():
    log_file = os.path.join(os.path.dirname(__file__), 'etl_process.log')
    logging.basicConfig(
        filename=log_file,
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger()

logger = setup_logger()

def log_success(message):
    logger.info(f'SUCCESS: {message}')

def log_failure(message):
    logger.error(f'FAILURE: {message}')