import json
import logging
from pathlib import Path


def load_config() -> dict:
    config_path = Path(__file__).resolve().parent / "config.json"
    with open(config_path, "r", encoding="utf-8") as config_file:
        return json.load(config_file)


def setup_logger(log_level: str) -> logging.Logger:
    """Configure logging."""
    config = load_config()
    log_file = config.get("log_file", "logs/workflow.log")
    log_path = Path(log_file)
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=str(log_path),
        level=getattr(logging, log_level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger(__name__)