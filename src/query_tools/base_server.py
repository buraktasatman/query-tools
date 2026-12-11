"""Reusable Base Class for MCP Tool Servers using MCP 2.x MCPServer."""

import asyncio
import logging
import sys
from typing import Any, Callable, TypeVar, Optional
from mcp.server.mcpserver import (
    MCPServer,
    ResourceSecurity,
)
from mcp.types import ToolAnnotations, Annotations, Icon
from query_tools.logging_config import setup_logging

_CallableT = TypeVar(
    "_CallableT", bound=Callable[..., Any]
)


class BaseMCPServer:
    """Base class for building custom Model
    Context Protocol (MCP) tool servers.

    To create a new MCP server:
    1. Subclass `BaseMCPServer`.
    2. Override `register_tools()` and/or `register_resources()` methods,
       or use `@server.tool()` and `@server.resource()` decorators.
    3. Call `server.main()` or run via asyncio.

    Example:
        class MyServer(BaseMCPServer):
            def register_tools(self) -> None:
                @self.tool()
                def add(a: int, b: int) -> int:
                    return a + b

        if __name__ == "__main__":
            MyServer(name="my-calc").main()
    """

    def __init__(
        self,
        name: str,
        version: str = "0.1.0",
        title: Optional[str] = None,
        description: Optional[str] = None,
        log_level: str = "INFO",
    ) -> None:
        setup_logging(log_level)
        self.server = MCPServer(
            name=name,
            version=version,
            title=title or f"{name.title()} MCP Server",
            description=description or f"MCP server for {name}.",
            log_level=log_level,  # type: ignore
        )
        self.logger = logging.getLogger(name)

        # Register tools and resources defined by subclasses
        self.register_tools()
        self.register_resources()
        self.register_prompts()

    def register_tools(self) -> None:
        """Override this method in subclasses to register MCP tools."""

    def register_resources(self) -> None:
        """Override this method in subclasses to register MCP resources."""

    def register_prompts(self) -> None:
        """Override this method in subclasses to register MCP prompts."""

    def tool(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # noqa: E501
        self,
        name: str | None = None,
        title: str | None = None,
        description: str | None = None,
        annotations: ToolAnnotations | None = None,
        icons: list[Icon] | None = None,
        meta: dict[str, Any] | None = None,
        structured_output: bool | None = None,
    ) -> Callable[
        [_CallableT], _CallableT
    ]:
        """Decorator shortcut to register a tool
        on the underlying MCP server.
        """
        return self.server.tool(
            name=name,
            title=title,
            description=description,
            annotations=annotations,
            icons=icons,
            meta=meta,
            structured_output=structured_output,
        )

    def resource(  # pylint: disable=too-many-arguments,too-many-positional-arguments  # noqa: E501
        self,
        uri: str,
        *,
        name: str | None = None,
        title: str | None = None,
        description: str | None = None,
        mime_type: str | None = None,
        icons: list[Icon] | None = None,
        annotations: Annotations | None = None,
        meta: dict[str, Any] | None = None,
        security: ResourceSecurity | None = None,
    ) -> Callable[
        [_CallableT], _CallableT
    ]:
        """Decorator shortcut to register a resource
        on the underlying MCP server.
        """
        return self.server.resource(
            uri=uri,
            name=name,
            title=title,
            description=description,
            mime_type=mime_type,
            icons=icons,
            annotations=annotations,
            meta=meta,
            security=security,
        )

    def prompt(
        self,
        name: str | None = None,
        title: str | None = None,
        description: str | None = None,
        icons: list[Icon] | None = None,
    ) -> Callable[
        [_CallableT], _CallableT
    ]:
        """Decorator shortcut to register a prompt
        on the underlying MCP server.
        """
        return self.server.prompt(
            name=name,
            title=title,
            description=description,
            icons=icons,
        )

    async def run_stdio(self) -> None:
        """Run the MCP server using stdio transport asynchronously."""
        await self.server.run_stdio_async()

    def main(self) -> None:
        """Synchronous entry point for running
        MCP server via stdio transport.
        """
        try:
            asyncio.run(self.run_stdio())
        except KeyboardInterrupt:
            sys.exit(0)
