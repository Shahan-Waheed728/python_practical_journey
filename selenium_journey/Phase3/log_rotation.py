import logging
from logging.handlers import RotatingFileHandler
file_handler = RotatingFileHandler(
    "rotating.log",
    maxBytes= 1024,
    backupCount= 3,
    encoding= "utf-8"
)
console_handler = logging.StreamHandler()
logging.basicConfig(
    level= logging.DEBUG,
    handlers= [file_handler,console_handler],
    # mode = "a"
)
file_handler.setLevel(logging.DEBUG)
console_handler.setLevel(logging.WARNING)
logging.debug("Extracting book information.")
logging.info("Application started.")
logging.warning("Retry attempt failed.")
logging.error("Extraction failed.")
logging.critical("Application stop.")
for i in range(200):
    logging.info(f"Processing file number {i + 1}")