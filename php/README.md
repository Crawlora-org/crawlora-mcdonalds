# Crawlora McDonald's API client for PHP (`crawlora/mcdonalds`)

This PHP package calls Crawlora's hosted McDonald's API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering restaurant locations, national and restaurant menus, menu categories, and nutrition details. It does not call or scrape McDonald's directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-pricing)

## Install

```sh
composer require crawlora/mcdonalds
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Mcdonalds\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("mcdonalds-categories", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 6 API operations.

## Supported McDonald's API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mcdonalds/categories` | `mcdonalds-categories` | List McDonald's menu categories |
| `GET` | `/mcdonalds/item` | `mcdonalds-item` | Get one McDonald's item's nutrition |
| `GET` | `/mcdonalds/item-list` | `mcdonalds-item-list` | Get nutrition and allergen detail for a batch of McDonald's items |
| `GET` | `/mcdonalds/menu` | `mcdonalds-menu` | List one McDonald's menu category's items |
| `GET` | `/mcdonalds/restaurant-menu` | `mcdonalds-restaurant-menu` | Get one McDonald's restaurant's priced menu |
| `GET` | `/mcdonalds/restaurants` | `mcdonalds-restaurants` | Find McDonald's restaurants near a location |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-mcdonalds). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/docs/usage.md).
