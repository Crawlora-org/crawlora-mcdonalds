# Crawlora McDonald's API client for Ruby (`crawlora-mcdonalds`)

This Ruby gem calls Crawlora's hosted McDonald's API at `https://api.crawlora.net/api/v1`. It exposes 6 endpoints covering restaurant locations, national and restaurant menus, menu categories, and nutrition details; it does not call or scrape McDonald's directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-pricing)

## Install

```ruby
gem "crawlora-mcdonalds"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/mcdonalds"

client = Crawlora::Mcdonalds::Client.new
result = client.request("mcdonalds-categories", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 6 API operations.

```ruby
client = Crawlora::Mcdonalds::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported McDonald's API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mcdonalds/categories` | `mcdonalds-categories` | List McDonald's menu categories |
| `GET` | `/mcdonalds/item` | `mcdonalds-item` | Get one McDonald's item's nutrition |
| `GET` | `/mcdonalds/item-list` | `mcdonalds-item-list` | Get nutrition and allergen detail for a batch of McDonald's items |
| `GET` | `/mcdonalds/menu` | `mcdonalds-menu` | List one McDonald's menu category's items |
| `GET` | `/mcdonalds/restaurant-menu` | `mcdonalds-restaurant-menu` | Get one McDonald's restaurant's priced menu |
| `GET` | `/mcdonalds/restaurants` | `mcdonalds-restaurants` | Find McDonald's restaurants near a location |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-mcdonalds) for account setup, the API operation reference, and release history.
