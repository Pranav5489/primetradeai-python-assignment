"""Logging configuration for the trading bot."""

import logging
import os
from typing import Optional

def setup_logger(log_file: str = "logs/trading_bot.log") -> logging.Logger:
    """
    Set up the application logger.

    Args:
        log_file: Path to the log file.

    Returns:
        Configured logger instance.
    """
    os.makedirs(os.path.dirname(log_file), exist_ok=True)

    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Prevent adding handlers multiple times
    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        
        # We only add the file handler to prevent noisy logs in the console
        # The CLI handles user-facing output via rich.
        logger.addHandler(file_handler)

    return logger
