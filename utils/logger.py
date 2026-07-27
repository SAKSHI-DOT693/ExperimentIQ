import logging
import os


def setup_logger():
    """
    Configure application logger.
    """

    if not os.path.exists("logs"):
        os.makedirs("logs")

    logger = logging.getLogger("ExperimentIQ")

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler("logs/experimentiq.log")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger