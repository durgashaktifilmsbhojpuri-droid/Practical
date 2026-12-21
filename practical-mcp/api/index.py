"""Vercel serverless ASGI entry point for practical-mcp.

Vercel's Python runtime imports this module and serves the exported `app`.
The streamable-http transport is used so MCP clients can connect over HTTPS.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from practical_mcp.server import build_server

app = build_server().streamable_http_app()
