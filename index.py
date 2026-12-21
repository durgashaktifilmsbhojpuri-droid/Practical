"""Top-level Vercel Python entrypoint.

Vercel's Python runtime looks for an entrypoint at the project root. This file
re-exports the ASGI app defined in `api/index.py`.
"""

from api.index import app
