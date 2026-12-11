"""Configuration management for Query Tools MCP Server using Pydantic.

Reads and validates configuration from `config.json`, providing robust
defaults, type safety, and fallback handling.
"""

import json
import logging
from pathlib import Path
from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

logger = logging.getLogger("query_tools.config")


class AppConfig(BaseModel):
    """Application configuration model defined with Pydantic."""

    server_name: str = Field(
        default="query-tools", description="Name of the MCP server"
    )
    server_version: str = Field(
        default="0.1.0", description="Version of the MCP server"
    )
    log_level: str = Field(
        default="INFO",
        description="Logging level (DEBUG, INFO, WARNING, ERROR)",
    )
    timeout: float = Field(
        default=30.0, description="Default operation timeout in seconds"
    )
    max_results: int = Field(
        default=100, description="Maximum number of query results to return"
    )
    custom_settings: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional custom configuration key-value pairs",
    )


def load_config(config_path: Optional[str | Path] = None) -> AppConfig:
    """Load configuration from a JSON file.

    Search order for config.json:
    1. Explicitly provided `config_path`.
    2. `config.json` in the current working directory.
    3. `config.json` located relative to this package or project root.

    If the file does not exist, logs an info message and
    returns default configuration.
    If parsing or validation fails, logs a warning and
    returns default configuration.

    Args:
        config_path: Optional path to the configuration file.

    Returns:
        AppConfig instance containing validated configuration settings.
    """
    candidate_paths: list[Path] = []

    if config_path:
        candidate_paths.append(Path(config_path))

    candidate_paths.append(Path("config.json"))

    # Also check project root relative to this file if running from elsewhere
    current_file = Path(__file__).resolve()
    project_root_config = (
        current_file.parents[3] / "config.json"
    )
    candidate_paths.append(project_root_config)

    target_path: Optional[Path] = None
    for path in candidate_paths:
        if path.is_file():
            target_path = path
            break

    if not target_path:
        logger.info(
            "No config.json found in candidate paths. "
            "Using default AppConfig settings."
        )
        return AppConfig()

    try:
        logger.info("Loading configuration from %s", target_path)
        with open(target_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)

        config = AppConfig(**raw_data)
        logger.debug(
            "Configuration successfully loaded and validated: %s", config
        )
        return config
    except json.JSONDecodeError as e:
        logger.warning(
            "Failed to parse JSON from config file %s: %s. Using defaults.",
            target_path,
            e,
        )
        return AppConfig()
    except Exception as e:  # pylint: disable=broad-exception-caught
        logger.warning(
            "Error validating configuration from %s: %s. Using defaults.",
            target_path,
            e,
        )
        return AppConfig()
