import logging
logging.basicConfig(
    level=logging.DEBUG,
    filename = "scraping.log",
    filemode= "a",
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y:%m:%d %H:%M:%S"
    )
logging.debug("Extracting book information.")
logging.info("Scraping job started.")
logging.warning("Stale element detected.")
logging.error("Book extraction failed.")
logging.critical("Browser initialization failed.")