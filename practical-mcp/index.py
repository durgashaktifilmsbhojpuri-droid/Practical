"""Vercel Python entrypoint for the practical-mcp subfolder.

Used when the Vercel Root Directory is set to `practical-mcp`.
"""
from mcp.server.transport_security import TransportSecuritySettings
from practical_mcp.server import build_server

_TS = TransportSecuritySettings(enable_dns_rebinding_protection=False)
app = build_server().streamable_http_app(transport_security=_TS)
