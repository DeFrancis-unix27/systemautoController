import logging
from pathlib import Path 
import sys,platform
from logging.handlers import RotatingFileHandler
from utils.os_detect import os_type
from utils.logger import LOG_STATUS, LOGFILE

APP_NAME = "auto_control"

#----Paths-------------------------------------------------
ROOTPATH = Path.cwd()
match os_type:
    case "windows":
        LOGDIR = ROOTPATH / "logs"
    case "linux":
        LOGDIR = Path("/var/log/auto_control")
    case _:
        print("Unsupported OS")
        sys.exit(1)

LOGDIR.mkdir(parents=True, exist_ok=True)
LOGFILE = ROOTPATH / "system.log"

#-----------------Log Setup-------------------------
LOG_STATUS = logging.INFO

formats = logging.Formatter("%(asctime)s | %(name)s | %(levelname)s | %(message)s at %(filename)s")

file_handler = RotatingFileHandler(
    LOGFILE, maxBytes=5 * 1024 *1024, backupCount=5
)

file_handler.setFormatter(formats)

console_handler = logging.StreamHandler()
console_handler.setFormatter(formats)

logging.basicConfig(
    level=LOG_STATUS,
    handlers=[file_handler, console_handler]
)

def set_logger(name: str = APP_NAME) -> logging.Logger:
    return logging.setLogger(name)