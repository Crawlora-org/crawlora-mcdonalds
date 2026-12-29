# McDonald's clients for Crawlora

Official Crawlora client packages for the hosted McDonald's API. Access 6 API endpoints covering restaurant locations, national and restaurant menus, menu categories, and nutrition details from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape McDonald's locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by McDonald's or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/mcdonalds`](javascript/README.md)
- Python: [`crawlora-mcdonalds`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-mcdonalds`](go.mod)
- Ruby: [`crawlora-mcdonalds`](ruby/README.md)
- Java: [`net.crawlora:crawlora-mcdonalds:0.1.0`](java/README.md)
- PHP: [`crawlora/mcdonalds`](php/README.md)
- Rust: [`crawlora-mcdonalds`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 6 selected public McDonald's API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mcdonalds/categories` | `mcdonalds-categories` | List McDonald's menu categories |
| `GET` | `/mcdonalds/item` | `mcdonalds-item` | Get one McDonald's item's nutrition |
| `GET` | `/mcdonalds/item-list` | `mcdonalds-item-list` | Get nutrition and allergen detail for a batch of McDonald's items |
| `GET` | `/mcdonalds/menu` | `mcdonalds-menu` | List one McDonald's menu category's items |
| `GET` | `/mcdonalds/restaurant-menu` | `mcdonalds-restaurant-menu` | Get one McDonald's restaurant's priced menu |
| `GET` | `/mcdonalds/restaurants` | `mcdonalds-restaurants` | Find McDonald's restaurants near a location |

## License

MIT. See [LICENSE](LICENSE).
