import logging
import logging.handlers
import json
from pathlib import Path
from datetime import datetime

LOG_DIR = Path(__file__).parent.parent.parent / "logs"
LOG_DIR.mkdir(exist_ok=True)

class CustomJSONFormatter(logging.Formatter):

    """
    Custom JSON formatter for structured logging.
    This formatter formats log records as JSON objects, including timestamp, log level, logger name, message, module, function, line number, and exception information if available.
    This allows for easier parsing and analysis of log data, especially when using log management tools that support JSON logs.
    The format method is overridden to create a log record dictionary and convert it to a JSON string before returning it. If the log record contains exception information, it is included in the log record as well.
    This formatter can be used in conjunction with logging handlers to output structured logs to various destinations such as console or log files.
    """

    def format(self, record):
        log_record = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno,
        }

        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_record)
    
def setup_logger(name: str) -> logging.Logger:

    """
    Set up a logger with the specified name, including console and file handlers with appropriate formatting.
    Args:
        name (str): The name of the logger to set up.
    Returns:
        logging.Logger: The configured logger instance.
    This function creates a logger with the specified name and configures it with three handlers:
    1. Console Handler: Outputs log messages to the console with a simple text format that includes the timestamp, logger name, log level, and message.
    2. File Handler: Writes log messages to a rotating file with a JSON format that includes detailed information about the log record. 
    The file handler rotates the log file when it reaches a certain size (5 MB) and keeps a specified number of backup files (5).
    3. Error Handler: Writes log messages with level ERROR or higher to a separate rotating file with the same JSON format as the file handler. 
    This allows for easier identification and analysis of error logs.
    The logger is set to the DEBUG level, allowing it to capture all log messages at that level and above. 
    The handlers are added to the logger, and the configured logger instance is returned for use in the application.
    """

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console_handler.setFormatter(console_formatter)

    file_handler = logging.handlers.RotatingFileHandler(
        LOG_DIR / f"{name}.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(CustomJSONFormatter())

    error_handler = logging.handlers.RotatingFileHandler(
        LOG_DIR / f"{name}_error.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=5
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(CustomJSONFormatter())

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)

    return logger


logger = setup_logger("app_logger")
