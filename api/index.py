"""Vercel serverless ASGI entry point for practical-mcp.

This file lives at the repository root. It loads the `practical_mcp` package
from the `practical-mcp/` subfolder by file path, so deployment does not
depend on `../skills` or on PYTHONPATH.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
candidates = [here, here.parent, here.parent.parent]
ROOT = None
for c in candidates:
    if (c / "practical-mcp" / "practical_mcp" / "__init__.py").is_file():
        ROOT = c
        break
if ROOT is None:
    ROOT = here.parent
MCP_DIR = ROOT / "practical-mcp"
PKG_DIR = MCP_DIR / "practical_mcp"

# Make the package importable for any sub-imports it does.
if str(MCP_DIR) not in sys.path:
    sys.path.insert(0, str(MCP_DIR))

# Load practical_mcp.server directly from its file, in case sys.path
# manipulation alone is not enough (e.g. when imported by Vercel).
spec = importlib.util.spec_from_file_location(
    "practical_mcp.server",
    PKG_DIR / "server.py",
)
# Ensure the package module exists first so relative imports resolve.
pkg_spec = importlib.util.spec_from_file_location(
    "practical_mcp",
    PKG_DIR / "__init__.py",
)
pkg_mod = importlib.util.module_from_spec(pkg_spec)
sys.modules["practical_mcp"] = pkg_mod
pkg_spec.loader.exec_module(pkg_mod)

server_mod = importlib.util.module_from_spec(spec)
sys.modules["practical_mcp.server"] = server_mod
spec.loader.exec_module(server_mod)

from mcp.server.transport_security import TransportSecuritySettings

_TS = TransportSecuritySettings(enable_dns_rebinding_protection=False)
app = server_mod.build_server().streamable_http_app(transport_security=_TS)
