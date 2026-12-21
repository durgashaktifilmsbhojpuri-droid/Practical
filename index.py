"""Top-level Vercel Python entrypoint.

Re-exports the ASGI app defined in `api/index.py`.
"""

from api.index import app
