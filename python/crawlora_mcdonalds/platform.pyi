from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsRestaurantsResponseDoc = TypedDict('ModelMcdonaldsRestaurantsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsRestaurantsResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsRestaurantsResponse = TypedDict('ModelMcdonaldsRestaurantsResponse', {
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'restaurants': NotRequired[list[ModelMcdonaldsRestaurant]],
    'source_url': NotRequired[str],
}, total=False)

ModelMcdonaldsRestaurant = TypedDict('ModelMcdonaldsRestaurant', {
    'address': NotRequired[str],
    'city': NotRequired[str],
    'delivery_url': NotRequired[str],
    'drive_thru_hours': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'facilities': NotRequired[list[str]],
    'hours': NotRequired[list[ModelMcdonaldsRestaurantHours]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'open_status': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'store_id': NotRequired[str],
    'telephone': NotRequired[str],
    'timezone': NotRequired[str],
    'today_hours': NotRequired[str],
}, total=False)

ModelMcdonaldsRestaurantHours = TypedDict('ModelMcdonaldsRestaurantHours', {
    'day_of_week': NotRequired[str],
    'hours': NotRequired[str],
}, total=False)

ModelMcdonaldsRestaurantMenuResponseDoc = TypedDict('ModelMcdonaldsRestaurantMenuResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsRestaurantMenuResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsRestaurantMenuResponse = TypedDict('ModelMcdonaldsRestaurantMenuResponse', {
    'count': NotRequired[int],
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelMcdonaldsRestaurantMenuItem]],
    'source_url': NotRequired[str],
    'store_id': NotRequired[str],
}, total=False)

ModelMcdonaldsRestaurantMenuItem = TypedDict('ModelMcdonaldsRestaurantMenuItem', {
    'choices': NotRequired[list[ModelMcdonaldsRestaurantMenuChoice]],
    'delivery_price': NotRequired[float],
    'eat_in_price': NotRequired[float],
    'family_group': NotRequired[str],
    'image_url': NotRequired[str],
    'item_id': NotRequired[str],
    'name': NotRequired[str],
    'pickup_price': NotRequired[float],
}, total=False)

ModelMcdonaldsRestaurantMenuChoice = TypedDict('ModelMcdonaldsRestaurantMenuChoice', {
    'options': NotRequired[list[ModelMcdonaldsRestaurantMenuChoiceOption]],
}, total=False)

ModelMcdonaldsRestaurantMenuChoiceOption = TypedDict('ModelMcdonaldsRestaurantMenuChoiceOption', {
    'item_id': NotRequired[str],
    'name': NotRequired[str],
    'price_delta': NotRequired[float],
}, total=False)

ModelMcdonaldsMenuResponseDoc = TypedDict('ModelMcdonaldsMenuResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsMenuResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsMenuResponse = TypedDict('ModelMcdonaldsMenuResponse', {
    'category': NotRequired[str],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelMcdonaldsMenuItemSummary]],
    'source_url': NotRequired[str],
}, total=False)

ModelMcdonaldsMenuItemSummary = TypedDict('ModelMcdonaldsMenuItemSummary', {
    'calories': NotRequired[str],
    'image_url': NotRequired[str],
    'item_id': NotRequired[str],
    'name': NotRequired[str],
    'product_url': NotRequired[str],
}, total=False)

ModelMcdonaldsItemListResponseDoc = TypedDict('ModelMcdonaldsItemListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsItemListResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsItemListResponse = TypedDict('ModelMcdonaldsItemListResponse', {
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelMcdonaldsItemListEntry]],
    'requested': NotRequired[list[str]],
    'source_url': NotRequired[str],
}, total=False)

ModelMcdonaldsItemListEntry = TypedDict('ModelMcdonaldsItemListEntry', {
    'allergens': NotRequired[str],
    'components': NotRequired[list[ModelMcdonaldsItemComponent]],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'ingredients': NotRequired[str],
    'item_id': NotRequired[str],
    'name': NotRequired[str],
    'nutrients': NotRequired[list[ModelMcdonaldsNutrient]],
}, total=False)

ModelMcdonaldsNutrient = TypedDict('ModelMcdonaldsNutrient', {
    'daily_value': NotRequired[str],
    'key': NotRequired[str],
    'name': NotRequired[str],
    'unit': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelMcdonaldsItemComponent = TypedDict('ModelMcdonaldsItemComponent', {
    'allergens': NotRequired[str],
    'ingredients': NotRequired[str],
}, total=False)

ModelMcdonaldsItemResponseDoc = TypedDict('ModelMcdonaldsItemResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsItemResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsItemResponse = TypedDict('ModelMcdonaldsItemResponse', {
    'allergens': NotRequired[str],
    'country': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'image_url': NotRequired[str],
    'ingredients': NotRequired[str],
    'item_id': NotRequired[str],
    'name': NotRequired[str],
    'nutrients': NotRequired[list[ModelMcdonaldsNutrient]],
    'source_url': NotRequired[str],
}, total=False)

ModelMcdonaldsCategoriesResponseDoc = TypedDict('ModelMcdonaldsCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelMcdonaldsCategoriesResponse],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelMcdonaldsCategoriesResponse = TypedDict('ModelMcdonaldsCategoriesResponse', {
    'categories': NotRequired[list[ModelMcdonaldsCategory]],
    'count': NotRequired[int],
    'country': NotRequired[str],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelMcdonaldsCategory = TypedDict('ModelMcdonaldsCategory', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

McdonaldsCategoriesResponse = ModelMcdonaldsCategoriesResponseDoc
McdonaldsCategoriesParams = TypedDict('McdonaldsCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemResponse = ModelMcdonaldsItemResponseDoc
McdonaldsItemParams = TypedDict('McdonaldsItemParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_id': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemListResponse = ModelMcdonaldsItemListResponseDoc
McdonaldsItemListParams = TypedDict('McdonaldsItemListParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'item_ids': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsMenuResponse = ModelMcdonaldsMenuResponseDoc
McdonaldsMenuParams = TypedDict('McdonaldsMenuParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsRestaurantMenuResponse = ModelMcdonaldsRestaurantMenuResponseDoc
McdonaldsRestaurantMenuParams = TypedDict('McdonaldsRestaurantMenuParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_id': Required[str],
}, total=False)

McdonaldsRestaurantsResponse = ModelMcdonaldsRestaurantsResponseDoc
McdonaldsRestaurantsParams = TypedDict('McdonaldsRestaurantsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'latitude': Required[float],
    'longitude': Required[float],
    'radius': NotRequired[int],
    'max_results': NotRequired[int],
    'country': NotRequired[Literal['us', 'gb', 'ca', 'au', 'de', 'ie', 'nz', 'ch', 'nl', 'se']],
}, total=False)

class McdonaldsGroup:
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesDefaultParams]) -> McdonaldsCategoriesResponse: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemDefaultParams]) -> McdonaldsItemResponse: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListStreamParams]) -> BinaryIO: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListTextResponseParams]) -> str: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListDefaultParams]) -> McdonaldsItemListResponse: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuStreamParams]) -> BinaryIO: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuTextResponseParams]) -> str: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuDefaultParams]) -> McdonaldsMenuResponse: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuStreamParams]) -> BinaryIO: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuTextResponseParams]) -> str: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuDefaultParams]) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsStreamParams]) -> BinaryIO: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsTextResponseParams]) -> str: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsDefaultParams]) -> McdonaldsRestaurantsResponse: ...

OperationId = Literal[
    'mcdonalds-categories',
    'mcdonalds-item',
    'mcdonalds-item-list',
    'mcdonalds-menu',
    'mcdonalds-restaurant-menu',
    'mcdonalds-restaurants',
]

class CrawloraClient:
    mcdonalds: McdonaldsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-categories'],
        params: McdonaldsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-item'],
        params: McdonaldsItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsItemResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-item-list'],
        params: McdonaldsItemListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsItemListResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-menu'],
        params: McdonaldsMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsMenuResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-restaurant-menu'],
        params: McdonaldsRestaurantMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['mcdonalds-restaurants'],
        params: McdonaldsRestaurantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsRestaurantsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-categories'],
        params: McdonaldsCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-item'],
        params: McdonaldsItemParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsItemResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-item-list'],
        params: McdonaldsItemListParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsItemListResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-menu'],
        params: McdonaldsMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsMenuResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-restaurant-menu'],
        params: McdonaldsRestaurantMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['mcdonalds-restaurants'],
        params: McdonaldsRestaurantsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> McdonaldsRestaurantsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class McDonaldsClient(CrawloraClient):
    def __enter__(self) -> McDonaldsClient: ...
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[McdonaldsCategoriesDefaultParams]) -> McdonaldsCategoriesResponse: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemStreamParams]) -> BinaryIO: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemTextResponseParams]) -> str: ...
    @overload
    def item(self, **params: Unpack[McdonaldsItemDefaultParams]) -> McdonaldsItemResponse: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListStreamParams]) -> BinaryIO: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListTextResponseParams]) -> str: ...
    @overload
    def item_list(self, **params: Unpack[McdonaldsItemListDefaultParams]) -> McdonaldsItemListResponse: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuStreamParams]) -> BinaryIO: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuTextResponseParams]) -> str: ...
    @overload
    def menu(self, **params: Unpack[McdonaldsMenuDefaultParams]) -> McdonaldsMenuResponse: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuStreamParams]) -> BinaryIO: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuTextResponseParams]) -> str: ...
    @overload
    def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuDefaultParams]) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsStreamParams]) -> BinaryIO: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsTextResponseParams]) -> str: ...
    @overload
    def restaurants(self, **params: Unpack[McdonaldsRestaurantsDefaultParams]) -> McdonaldsRestaurantsResponse: ...

class AsyncMcDonaldsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncMcDonaldsClient: ...
    mcdonalds: _AsyncMcdonaldsGroup
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesDefaultParams]) -> McdonaldsCategoriesResponse: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemDefaultParams]) -> McdonaldsItemResponse: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListStreamParams]) -> BinaryIO: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListTextResponseParams]) -> str: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListDefaultParams]) -> McdonaldsItemListResponse: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuTextResponseParams]) -> str: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuDefaultParams]) -> McdonaldsMenuResponse: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuTextResponseParams]) -> str: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuDefaultParams]) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsStreamParams]) -> BinaryIO: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsTextResponseParams]) -> str: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsDefaultParams]) -> McdonaldsRestaurantsResponse: ...

class _AsyncMcdonaldsGroup:
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[McdonaldsCategoriesDefaultParams]) -> McdonaldsCategoriesResponse: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemStreamParams]) -> BinaryIO: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemTextResponseParams]) -> str: ...
    @overload
    async def item(self, **params: Unpack[McdonaldsItemDefaultParams]) -> McdonaldsItemResponse: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListStreamParams]) -> BinaryIO: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListTextResponseParams]) -> str: ...
    @overload
    async def item_list(self, **params: Unpack[McdonaldsItemListDefaultParams]) -> McdonaldsItemListResponse: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuTextResponseParams]) -> str: ...
    @overload
    async def menu(self, **params: Unpack[McdonaldsMenuDefaultParams]) -> McdonaldsMenuResponse: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuTextResponseParams]) -> str: ...
    @overload
    async def restaurant_menu(self, **params: Unpack[McdonaldsRestaurantMenuDefaultParams]) -> McdonaldsRestaurantMenuResponse: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsStreamParams]) -> BinaryIO: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsTextResponseParams]) -> str: ...
    @overload
    async def restaurants(self, **params: Unpack[McdonaldsRestaurantsDefaultParams]) -> McdonaldsRestaurantsResponse: ...

McdonaldsCategoriesDefaultParams = TypedDict('McdonaldsCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsCategoriesTextResponseParams = TypedDict('McdonaldsCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsCategoriesStreamParams = TypedDict('McdonaldsCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemDefaultParams = TypedDict('McdonaldsItemDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_id': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemTextResponseParams = TypedDict('McdonaldsItemTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_id': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemStreamParams = TypedDict('McdonaldsItemStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_id': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemListDefaultParams = TypedDict('McdonaldsItemListDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'item_ids': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemListTextResponseParams = TypedDict('McdonaldsItemListTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'item_ids': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsItemListStreamParams = TypedDict('McdonaldsItemListStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'item_ids': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsMenuDefaultParams = TypedDict('McdonaldsMenuDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsMenuTextResponseParams = TypedDict('McdonaldsMenuTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsMenuStreamParams = TypedDict('McdonaldsMenuStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'country': NotRequired[Literal['us', 'ca', 'gb', 'au', 'ie', 'nz', 'ch', 'se']],
}, total=False)

McdonaldsRestaurantMenuDefaultParams = TypedDict('McdonaldsRestaurantMenuDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_id': Required[str],
}, total=False)

McdonaldsRestaurantMenuTextResponseParams = TypedDict('McdonaldsRestaurantMenuTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_id': Required[str],
}, total=False)

McdonaldsRestaurantMenuStreamParams = TypedDict('McdonaldsRestaurantMenuStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_id': Required[str],
}, total=False)

McdonaldsRestaurantsDefaultParams = TypedDict('McdonaldsRestaurantsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'radius': NotRequired[int],
    'max_results': NotRequired[int],
    'country': NotRequired[Literal['us', 'gb', 'ca', 'au', 'de', 'ie', 'nz', 'ch', 'nl', 'se']],
}, total=False)

McdonaldsRestaurantsTextResponseParams = TypedDict('McdonaldsRestaurantsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'radius': NotRequired[int],
    'max_results': NotRequired[int],
    'country': NotRequired[Literal['us', 'gb', 'ca', 'au', 'de', 'ie', 'nz', 'ch', 'nl', 'se']],
}, total=False)

McdonaldsRestaurantsStreamParams = TypedDict('McdonaldsRestaurantsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'latitude': Required[float],
    'longitude': Required[float],
    'radius': NotRequired[int],
    'max_results': NotRequired[int],
    'country': NotRequired[Literal['us', 'gb', 'ca', 'au', 'de', 'ie', 'nz', 'ch', 'nl', 'se']],
}, total=False)
