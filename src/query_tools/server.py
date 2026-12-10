"""MCP Server instance definition using MCPServer (MCP 2.x)."""

from mcp.server import MCPServer
from query_tools.logging_config import setup_logging

# Setup stderr logging configuration to protect stdout JSON-RPC stream
setup_logging()

# Initialize MCPServer instance for Query Tools
server = MCPServer(
    name="query-tools",
    version="0.1.0",
    title="Query Tools MCP Server",
    description="MCP server providing data query and information retrieval tools.",
)
