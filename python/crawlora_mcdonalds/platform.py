"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class McDonaldsClient(CrawloraClient):
    """Synchronous McDonald's API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mcdonalds-python/0.1.0')
        super().__init__(*args, **kwargs)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-item', params, response_type=response_type, timeout=timeout, headers=headers)

    def item_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-item-list', params, response_type=response_type, timeout=timeout, headers=headers)

    def menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    def restaurant_menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-restaurant-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    def restaurants(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('mcdonalds-restaurants', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncMcDonaldsClient(AsyncCrawloraClient):
    """Asynchronous McDonald's API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-mcdonalds-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-item', params, response_type=response_type, timeout=timeout, headers=headers)

    async def item_list(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-item-list', params, response_type=response_type, timeout=timeout, headers=headers)

    async def menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    async def restaurant_menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-restaurant-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    async def restaurants(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('mcdonalds-restaurants', params, response_type=response_type, timeout=timeout, headers=headers)
