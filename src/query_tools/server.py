"""Query Tools MCP server implementation."""

import logging
import platform
import time
from typing import Any

from mcp import MCPError
from pydantic import BaseModel, Field

from query_tools.base_server import BaseMCPServer
from query_tools.config import load_config


class EchoInput(BaseModel):
    """Input model for echo tool."""

    message: str = Field(..., min_length=1, description="Message to echo")


class EchoOutput(BaseModel):
    """Output model for echo tool."""

    echoed: str


class PingOutput(BaseModel):
    """Output model for ping tool."""

    status: str
    timestamp: float
    platform: str


class QueryInput(BaseModel):
    """Input model for simulated query tool."""

    query: str = Field(..., min_length=1, description="Query text")
    limit: int = Field(default=10, ge=1, le=100)


class QueryOutput(BaseModel):
    """Output model for simulated query tool."""

    query: str
    limit: int
    matches: list[str]
    simulated: bool = True


class QueryToolsServer(BaseMCPServer):
    """MCP server providing ping, echo, query, resource,

    and prompt examples.
    """

    def __init__(self) -> None:
        self.app_config = load_config()
        super().__init__(
            name=self.app_config.server_name,
            version=self.app_config.server_version,
            title=f"{self.app_config.server_name.title()} MCP Server",
            description=(
                "MCP server providing data query "
                "and information retrieval tools."
            ),
            log_level=self.app_config.log_level,
        )

    def register_tools(self) -> None:
        @self.tool(
            name="ping",
            title="Ping",
            description="Return basic server status and a timestamp.",
        )
        def ping() -> PingOutput:
            return PingOutput(
                status="ok",
                timestamp=time.time(),
                platform=platform.platform(),
            )

        @self.tool(
            name="echo",
            title="Echo",
            description="Return the supplied message.",
        )
        def echo(payload: EchoInput) -> EchoOutput:
            return EchoOutput(echoed=payload.message)

        @self.tool(
            name="query",
            title="Simulated Query",
            description="Run a deterministic, simulated text query.",
        )
        def query(payload: QueryInput) -> QueryOutput:
            try:
                matches = [
                    f"Result {index}: match for '{payload.query}'"
                    for index in range(1, payload.limit + 1)
                ]
                return QueryOutput(
                    query=payload.query,
                    limit=payload.limit,
                    matches=matches,
                )
            except Exception as exc:
                logging.getLogger("query_tools").exception("Query tool failed")
                raise MCPError(
                    code=-32000,
                    message="Query execution failed",
                    data={"reason": str(exc)},
                ) from exc

    def register_resources(self) -> None:
        @self.resource(
            uri="query-tools://status",
            name="Server status",
            title="Server Status",
            description="Current Query Tools server configuration and status.",
            mime_type="application/json",
        )
        def status() -> dict[str, Any]:
            return {
                "name": self.app_config.server_name,
                "version": self.app_config.server_version,
                "status": "running",
                "max_results": self.app_config.max_results,
            }

        @self.resource(
            uri="query-tools://config",
            name="Server configuration",
            title="Server Configuration",
            description="Non-secret application configuration.",
            mime_type="application/json",
        )
        def configuration() -> dict[str, Any]:
            return self.app_config.model_dump(exclude={"custom_settings"})

    def register_prompts(self) -> None:
        @self.prompt(
            name="query-help",
            title="Query Help",
            description="Generate guidance for constructing a query.",
        )
        def query_help(topic: str = "general") -> str:
            return (
                f"Create a focused query about '{topic}' "
                "and use the query tool with an appropriate limit."
            )


query_tools_server = QueryToolsServer()
server = query_tools_server.server
