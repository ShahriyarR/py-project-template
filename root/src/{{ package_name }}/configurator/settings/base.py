import logging


def configure_logging(level: int = logging.INFO) -> None:
    """Configure root logging for the application."""
    logging.basicConfig(
        level=level,
        filename=None,
        format="[%(asctime)s] [%(levelname)s] %(message)s",
    )
