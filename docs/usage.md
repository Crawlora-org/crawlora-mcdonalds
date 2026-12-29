# McDonald's API endpoint reference and client usage

This reference lists all 6 public McDonald's API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/mcdonalds`, `crawlora-mcdonalds`, and `crawlora-mcdonalds` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape McDonald's locally; Crawlora is independent from and not endorsed by McDonald's or its owners.

The package tracks the public API contract revision `sha256:2ff14d5eca8919b4c1943c99b8fcc68c58cf57115f5f7a95e828b4c3ea9af11f` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `mcdonalds`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `mcdonalds.categories` | `GET /mcdonalds/categories` | `country` (query, optional; values: `us`, `ca`, `gb`, `au`, `ie`, `nz`, `ch`, `se`) | List McDonald's menu categories |
| `item` | `item` | `mcdonalds.item` | `GET /mcdonalds/item` | `item_id` (query, required), `country` (query, optional; values: `us`, `ca`, `au`, `ie`, `nz`, `ch`, `se`) | Get one McDonald's item's nutrition |
| `itemList` | `item_list` | `mcdonalds.item_list` | `GET /mcdonalds/item-list` | `item_ids` (query, required), `country` (query, optional; values: `us`, `ca`, `au`, `ie`, `nz`, `ch`, `se`) | Get nutrition and allergen detail for a batch of McDonald's items |
| `menu` | `menu` | `mcdonalds.menu` | `GET /mcdonalds/menu` | `category` (query, required), `country` (query, optional; values: `us`, `ca`, `gb`, `au`, `ie`, `nz`, `ch`, `se`) | List one McDonald's menu category's items |
| `restaurantMenu` | `restaurant_menu` | `mcdonalds.restaurant_menu` | `GET /mcdonalds/restaurant-menu` | `store_id` (query, required) | Get one McDonald's restaurant's priced menu |
| `restaurants` | `restaurants` | `mcdonalds.restaurants` | `GET /mcdonalds/restaurants` | `latitude` (query, required), `longitude` (query, required), `radius` (query, optional), `max_results` (query, optional), `country` (query, optional; values: `us`, `gb`, `ca`, `au`, `de`, `ie`, `nz`, `ch`, `nl`, `se`) | Find McDonald's restaurants near a location |

## Client forms

- JavaScript: import `McDonaldsClient` (also exported as `Client`) from `@crawlora-org/mcdonalds`; use `new McDonaldsClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `McDonaldsClient` (also exported as `Client`) from `crawlora_mcdonalds`; use `with McDonaldsClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncMcDonaldsClient`, used with `async with` and `await`.
- Rust: add `crawlora-mcdonalds` with Cargo; import `Client` and the generated operation parameter struct, then call `client.mcdonalds.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
