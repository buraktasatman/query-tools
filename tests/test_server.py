"""Tests for Query Tools MCP server tools, resources, and stdio transport."""

import asyncio
import sys

from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

from query_tools.server import server


def test_server_lists_and_calls_tools() -> None:
    """Test listing and calling ping, echo, and query tools."""
    async def scenario() -> None:
        tools = await server.list_tools()
        assert {tool.name for tool in tools} >= {"ping", "echo", "query"}

        ping = await server.call_tool("ping", {})
        assert ping.is_error is False
        assert ping.structured_content["status"] == "ok"

        echo = await server.call_tool(
            "echo", {"payload": {"message": "hello"}}
        )
        assert echo.is_error is False
        assert echo.structured_content["echoed"] == "hello"

        query = await server.call_tool(
            "query",
            {"payload": {"query": "python", "limit": 2}},
        )
        assert query.is_error is False
        assert len(query.structured_content["matches"]) == 2

    asyncio.run(scenario())


def test_server_lists_resources_and_prompt() -> None:
    """Test listing and reading resources and getting prompts."""
    async def scenario() -> None:
        resources = await server.list_resources()
        assert {str(resource.uri) for resource in resources} >= {
            "query-tools://status",
            "query-tools://config",
        }

        contents = await server.read_resource("query-tools://status")
        assert "running" in contents[0].content

        prompts = await server.list_prompts()
        assert {prompt.name for prompt in prompts} >= {"query-help"}

        prompt = await server.get_prompt("query-help", {"topic": "testing"})
        assert "testing" in prompt.messages[0].content.text

    asyncio.run(scenario())


def test_stdio_transport() -> None:
    """Test stdio transport client/server session initialization

    and tool listing.
    """
    async def scenario() -> None:
        parameters = StdioServerParameters(
            command=sys.executable,
            args=["-m", "query_tools.main"],
        )
        async with stdio_client(parameters) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                tools = await session.list_tools()
                assert "echo" in {tool.name for tool in tools.tools}

    asyncio.run(scenario())
