"""Typed McDonald's client for the Crawlora hosted API."""

from .platform import McDonaldsClient, AsyncMcDonaldsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = McDonaldsClient
AsyncClient = AsyncMcDonaldsClient
__version__ = '0.1.0'
DISPLAY_NAME = "McDonald's"
PLATFORM = 'mcdonalds'
CONTRACT_REVISION = 'sha256:2ff14d5eca8919b4c1943c99b8fcc68c58cf57115f5f7a95e828b4c3ea9af11f'

__all__ = [
    "McDonaldsClient", "AsyncMcDonaldsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
