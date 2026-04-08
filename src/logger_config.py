import logging


def setup_logger(log_level: str) -> logging.Logger:
    """Configure logging."""
    logging.basicConfig(
        filename="logs/workflow.log",
        level=getattr(logging, log_level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger(__name__)