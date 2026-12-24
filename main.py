import time
import logging


for i in range(3):
    logging.info(f"Tohle je pokus {i+1}")
    if i < 2:
        time.sleep(2)

logging.basicConfig(level=logging.INFO)
logging.info("Tento text se vypise do logu.")
logging.warning("Tento text je varovani.")
logging.error("Tento text je chyba.")
