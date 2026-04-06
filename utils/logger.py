"""
Ever Traduora - Logging Configuration
Provides standardized logging across the test framework.
Best practices:
  - Single logger per module via get_logger()
  - Structured log format with timestamps
  - Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
  - Both console and file handlers
"""
import os
import sys
import logging
from datetime import datetime
from logging.handlers import RotatingFileHandler
from typing import Optional


# === Configuration ===
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "logs")
LOG_FILE = f"test_execution_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d | %(message)s"
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
MAX_BYTES = 10 * 1024 * 1024  # 10 MB per log file
BACKUP_COUNT = 5  # Keep 5 rotated log files

# Log level mapping
LOG_LEVELS = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}


class CustomFormatter(logging.Formatter):
    """Custom formatter with color-coded console output"""

    COLORS = {
        logging.DEBUG: "\033[36m",      # Cyan
        logging.INFO: "\033[32m",       # Green
        logging.WARNING: "\033[33m",    # Yellow
        logging.ERROR: "\033[31m",      # Red
        logging.CRITICAL: "\033[35m",   # Magenta
    }
    RESET = "\033[0m"

    def __init__(self, fmt: str, datefmt: str, use_colors: bool = False):
        super().__init__(fmt, datefmt)
        self.use_colors = use_colors

    def format(self, record: logging.LogRecord) -> str:
        if self.use_colors and record.levelno in self.COLORS:
            # Temporarily modify the format
            original_fmt = self._style._fmt
            color = self.COLORS[record.levelno]
            self._style._fmt = f"{color}{self._style._fmt}{self.RESET}"
            result = super().format(record)
            self._style._fmt = original_fmt
            return result
        return super().format(record)


def setup_logging(
    level: str = "INFO",
    log_to_file: bool = True,
    log_to_console: bool = True,
) -> None:
    """
    Configure root logging for the test framework.
    Call this once at the start of test execution.

    Args:
        level: Log level string (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_to_file: Enable file logging with rotation
        log_to_console: Enable console logging with colors
    """
    log_level = LOG_LEVELS.get(level.upper(), logging.INFO)
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Clear existing handlers
    root_logger.handlers.clear()

    # Console handler
    if log_to_console:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_handler.setFormatter(CustomFormatter(LOG_FORMAT, DATE_FORMAT, use_colors=True))
        root_logger.addHandler(console_handler)

    # File handler with rotation
    if log_to_file:
        os.makedirs(LOG_DIR, exist_ok=True)
        log_file_path = os.path.join(LOG_DIR, LOG_FILE)
        file_handler = RotatingFileHandler(
            log_file_path,
            maxBytes=MAX_BYTES,
            backupCount=BACKUP_COUNT,
            encoding="utf-8",
        )
        file_handler.setLevel(log_level)
        file_handler.setFormatter(CustomFormatter(LOG_FORMAT, DATE_FORMAT, use_colors=False))
        root_logger.addHandler(file_handler)

        # Log file path for reference
        root_logger.info(f"Log file: {log_file_path}")


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance for a specific module/class.

    Args:
        name: Logger name (typically __name__)

    Returns:
        Configured logger instance
    """
    return logging.getLogger(name)


class TestLogger:
    """
    Wrapper for test-specific logging operations.
    Provides convenient methods for common test logging patterns.
    """

    def __init__(self, test_name: str):
        self.logger = logging.getLogger(f"test.{test_name}")

    def step(self, message: str):
        """Log a test step"""
        self.logger.info(f"STEP: {message}")

    def action(self, action_name: str, details: str = ""):
        """Log an action being performed"""
        log_msg = f"ACTION: {action_name}"
        if details:
            log_msg += f" - {details}"
        self.logger.info(log_msg)

    def verify(self, check_name: str, result: bool):
        """Log a verification result"""
        status = "PASSED" if result else "FAILED"
        self.logger.info(f"VERIFY: {check_name} - {status}")

    def error(self, message: str):
        """Log an error"""
        self.logger.error(f"ERROR: {message}")

    def debug(self, message: str):
        """Log debug information"""
        self.logger.debug(message)

    def warning(self, message: str):
        """Log a warning"""
        self.logger.warning(f"WARNING: {message}")