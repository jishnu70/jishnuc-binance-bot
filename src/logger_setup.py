# src/logger_setup.py

import logging
import json
from logging.handlers import RotatingFileHandler

LOGFILE = "bot.log"


class JSONFormatter(logging.Formatter):
    def format(self, record):
        payload = {
            "time": self.formatTime(record, "%d-%m-%YT%H:%M:%S"),
            "level": record.levelname,
            "module": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            payload["exc_info"] = self.formatException(record.exc_info)
        return json.dumps(payload)


def get_logger(name=__name__):
    logger = logging.getLogger(name)

    # if logger already initialized return that
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)
    handlers = RotatingFileHandler(LOGFILE, maxBytes=5_000_000, backupCount=3)
    handlers.setFormatter(JSONFormatter())
    logger.addHandler(handlers)
    ch = logging.StreamHandler()
    ch.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
    logger.addHandler(ch)
    return logger
