# Crawlora McDonald's Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `6`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| mcdonalds | `mcdonalds.categories` | `mcdonalds-categories` | `GET /mcdonalds/categories` | `country` (query String enum{us, ca, gb, au, ie, nz, ch, se}) | `ApiKeyAuth` | `McdonaldsCategoriesResponse` |  |
| mcdonalds | `mcdonalds.item` | `mcdonalds-item` | `GET /mcdonalds/item` | `item_id` (query String required)<br>`country` (query String enum{us, ca, au, ie, nz, ch, se}) | `ApiKeyAuth` | `McdonaldsItemResponse` |  |
| mcdonalds | `mcdonalds.item_list` | `mcdonalds-item-list` | `GET /mcdonalds/item-list` | `item_ids` (query String required)<br>`country` (query String enum{us, ca, au, ie, nz, ch, se}) | `ApiKeyAuth` | `McdonaldsItemListResponse` |  |
| mcdonalds | `mcdonalds.menu` | `mcdonalds-menu` | `GET /mcdonalds/menu` | `category` (query String required)<br>`country` (query String enum{us, ca, gb, au, ie, nz, ch, se}) | `ApiKeyAuth` | `McdonaldsMenuResponse` |  |
| mcdonalds | `mcdonalds.restaurant_menu` | `mcdonalds-restaurant-menu` | `GET /mcdonalds/restaurant-menu` | `store_id` (query String required) | `ApiKeyAuth` | `McdonaldsRestaurantMenuResponse` |  |
| mcdonalds | `mcdonalds.restaurants` | `mcdonalds-restaurants` | `GET /mcdonalds/restaurants` | `latitude` (query f64 required)<br>`longitude` (query f64 required)<br>`radius` (query i64)<br>`max_results` (query i64)<br>`country` (query String enum{us, gb, ca, au, de, ie, nz, ch, nl, se}) | `ApiKeyAuth` | `McdonaldsRestaurantsResponse` |  |
