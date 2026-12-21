"""Vercel Python entrypoint for the practical-mcp subfolder.

Used when the Vercel Root Directory is set to `practical-mcp`.
"""
from practical_mcp.server import build_server

app = build_server().streamable_http_app()
