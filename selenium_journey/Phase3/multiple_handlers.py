import logging
file_handler = logging.FileHandler(
    "practice.log",
    mode= "a",
    encoding= "utf-8"
)
console_handler = logging.StreamHandler()
logging.basicConfig(
    level= logging.DEBUG,
    handlers= [file_handler,console_handler]
)
file_handler.setLevel(logging.DEBUG)
console_handler.setLevel(logging.WARNING)
logging.debug("Extracting book information.")
logging.info("Application started.")
logging.warning("Retry attempt failed.")
logging.error("Extraction failed.")
logging.critical("Application stop.")