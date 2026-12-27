import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s | %(message)s",
)

logging.debug("Ye debug line abhi hide hogi")
logging.info("Batch job started")
logging.warning("Disk space 85% full")
logging.error("Row 42 skipped: invalid price")
