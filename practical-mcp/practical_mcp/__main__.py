"""Run the GEO MCP server: `python -m practical_mcp [--transport stdio]`."""

from __future__ import annotations

import argparse
import os

from .server import build_server


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="practical-mcp",
        description="MCP server for the Practical GEO skills and helper scripts.",
    )
    parser.add_argument(
        "--transport",
        choices=("stdio", "streamable-http"),
        default=os.environ.get("PRACTICAL_MCP_TRANSPORT", "stdio"),
        help="Transport mode. Default: stdio.",
    )
    args = parser.parse_args()
    server = build_server()
    server.run(transport=args.transport)


if __name__ == "__main__":
    main()
