"""MCP Server instance definition using MCPServer (MCP 2.x)."""

from mcp.server import MCPServer

# Initialize MCPServer instance for Query Tools
server = MCPServer(
    name="query-tools",
    version="0.1.0",
    title="Query Tools MCP Server",
    description="MCP server providing data query and information retrieval tools.",
)
