# Crawlora McDonald's JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mcdonalds | `mcdonalds.categories` | `mcdonalds-categories` | `GET /mcdonalds/categories` | `country` (query "us" \| "ca" \| "gb" \| "au" \| "ie" \| "nz" \| "ch" \| "se") | `ApiKeyAuth` | `McdonaldsCategoriesResponse` |  |
| mcdonalds | `mcdonalds.item` | `mcdonalds-item` | `GET /mcdonalds/item` | `item_id` (query string required)<br>`country` (query "us" \| "ca" \| "au" \| "ie" \| "nz" \| "ch" \| "se") | `ApiKeyAuth` | `McdonaldsItemResponse` |  |
| mcdonalds | `mcdonalds.itemList` | `mcdonalds-item-list` | `GET /mcdonalds/item-list` | `item_ids` (query string required)<br>`country` (query "us" \| "ca" \| "au" \| "ie" \| "nz" \| "ch" \| "se") | `ApiKeyAuth` | `McdonaldsItemListResponse` |  |
| mcdonalds | `mcdonalds.menu` | `mcdonalds-menu` | `GET /mcdonalds/menu` | `category` (query string required)<br>`country` (query "us" \| "ca" \| "gb" \| "au" \| "ie" \| "nz" \| "ch" \| "se") | `ApiKeyAuth` | `McdonaldsMenuResponse` |  |
| mcdonalds | `mcdonalds.restaurantMenu` | `mcdonalds-restaurant-menu` | `GET /mcdonalds/restaurant-menu` | `store_id` (query string required) | `ApiKeyAuth` | `McdonaldsRestaurantMenuResponse` |  |
| mcdonalds | `mcdonalds.restaurants` | `mcdonalds-restaurants` | `GET /mcdonalds/restaurants` | `latitude` (query number required)<br>`longitude` (query number required)<br>`radius` (query number)<br>`max_results` (query number)<br>`country` (query "us" \| "gb" \| "ca" \| "au" \| "de" \| "ie" \| "nz" \| "ch" \| "nl" \| "se") | `ApiKeyAuth` | `McdonaldsRestaurantsResponse` |  |
