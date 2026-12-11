"""Entry point for the Query Tools MCP Server."""

import asyncio
import sys
from query_tools.logging_config import setup_logging
from query_tools.server import server


async def main() -> None:
    """Run the MCP server using stdio transport."""
    setup_logging()
    await server.run_stdio_async()


def entrypoint() -> None:
    """Synchronous package entry point for stdio transport."""
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    entrypoint()
