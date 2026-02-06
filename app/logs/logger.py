import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

logger = logging.getLogger("ingestion_logger")
logger.setLevel(logging.INFO)

handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=5_000_000,   # 5 MB
    backupCount=3
)

formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(message)s"
)

handler.setFormatter(formatter)
logger.addHandler(handler)

def log_ingestion(
    *,
    source: str,
    entity_id: str,
    variable_code: str,
    status: str,
    message: str = "Recibido"
):
    logger.info(
        f"source={source} | "
        f"entity_id={entity_id} | "
        f"variable_code={variable_code} | "
        f"status={status} | "
        f"message={message}"
    )
