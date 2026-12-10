"""MCP Server instance definition using MCPServer (MCP 2.x) and config management."""

from mcp.server import MCPServer
from query_tools.config import load_config
from query_tools.logging_config import setup_logging

# Load configuration from config.json (or defaults)
config = load_config()

# Setup stderr logging configuration with configured log level
setup_logging(config.log_level)

# Initialize MCPServer instance for Query Tools using configuration
server = MCPServer(
    name=config.server_name,
    version=config.server_version,
    title=f"{config.server_name.title()} MCP Server",
    description="MCP server providing data query and information retrieval tools.",
    log_level=config.log_level,  # type: ignore
)
