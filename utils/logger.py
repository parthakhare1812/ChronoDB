import os
import logging
from logging.handlers import RotatingFileHandler


class ChronoLogger:
    """
    Centralized logging system
    for ChronoDB.
    """

    LOG_DIR = "logs"

    LOG_FILE = "logs/chronodb.log"

    def __init__(self):

        os.makedirs(
            self.LOG_DIR,
            exist_ok=True
        )

        self.logger = logging.getLogger(
            "ChronoDB"
        )

        self.logger.setLevel(
            logging.DEBUG
        )

        if not self.logger.handlers:

            formatter = logging.Formatter(
                (
                    "[%(asctime)s] "
                    "[%(levelname)s] "
                    "[%(filename)s:%(lineno)d] "
                    "%(message)s"
                )
            )

            console_handler = (
                logging.StreamHandler()
            )

            console_handler.setLevel(
                logging.INFO
            )

            console_handler.setFormatter(
                formatter
            )

            file_handler = (
                RotatingFileHandler(
                    self.LOG_FILE,
                    maxBytes=5 * 1024 * 1024,
                    backupCount=5
                )
            )

            file_handler.setLevel(
                logging.DEBUG
            )

            file_handler.setFormatter(
                formatter
            )

            self.logger.addHandler(
                console_handler
            )

            self.logger.addHandler(
                file_handler
            )

    def info(self, message):

        self.logger.info(message)

    def warning(self, message):

        self.logger.warning(message)

    def error(self, message):

        self.logger.error(message)

    def critical(self, message):

        self.logger.critical(message)

    def debug(self, message):

        self.logger.debug(message)

    def exception(self, message):

        self.logger.exception(message)


logger = ChronoLogger()