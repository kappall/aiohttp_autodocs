from __future__ import annotations

import importlib.metadata

from ._builder import build_openapi
from .config import OpenAPIConfig
from .decorator import PathParam, QueryParam, docs

__all__ = ["docs", "build_openapi", "OpenAPIConfig", "QueryParam", "PathParam"]
__version__ = importlib.metadata.version("aiohttp-autodocs")
