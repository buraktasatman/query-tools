"""Stderr-based logging configuration for Query Tools MCP Server.

Ensures all log output goes to stderr to prevent interference with JSON-RPC
communication over stdout in MCP stdio transport mode.
"""

import logging
import sys
from typing import Optional


def setup_logging(
    level: str = "INFO",
    format_str: Optional[str] = None,
) -> None:
    """Configure Python logging to output exclusively to sys.stderr.

    Args:
        level: Logging level (e.g., "DEBUG", "INFO", "WARNING", "ERROR").
        format_str: Optional custom log message format string.
    """
    numeric_level = getattr(logging, level.upper(), logging.INFO)

    default_format = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
    log_format = format_str or default_format

    # Create handler targeting stderr
    stderr_handler = logging.StreamHandler(sys.stderr)
    stderr_handler.setLevel(numeric_level)
    stderr_handler.setFormatter(logging.Formatter(log_format))

    # Configure root logger or query_tools logger
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)

    # Remove existing handlers to avoid duplicate logs if called multiple times
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    root_logger.addHandler(stderr_handler)

    # Ensure specific loggers (like query_tools) propagate correctly
    query_logger = logging.getLogger("query_tools")
    query_logger.setLevel(numeric_level)
