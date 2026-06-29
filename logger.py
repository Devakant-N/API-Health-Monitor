# ==========================================
# Logger Module
# ==========================================

import logging
from config import LOG_FILE

# Configure logger

logging.basicConfig(

    filename=LOG_FILE,

    level=logging.INFO,

    format="%(asctime)s | %(levelname)s | %(message)s"

)

def log_info(message):
    """
    Log informational messages.
    """
    logging.info(message)


def log_error(message):
    """
    Log error messages.
    """
    logging.error(message)