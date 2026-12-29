# Crawlora McDonald's API client for Java

The official Java client for Crawlora's hosted McDonald's API. It exposes 6 endpoints covering restaurant locations, national and restaurant menus, menu categories, and nutrition details. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-mcdonalds</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-console) to get an API key.

```java
import net.crawlora.mcdonalds.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.categories(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported McDonald's API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-mcdonalds/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/mcdonalds/categories` | `mcdonalds-categories` | List McDonald's menu categories |
| `GET` | `/mcdonalds/item` | `mcdonalds-item` | Get one McDonald's item's nutrition |
| `GET` | `/mcdonalds/item-list` | `mcdonalds-item-list` | Get nutrition and allergen detail for a batch of McDonald's items |
| `GET` | `/mcdonalds/menu` | `mcdonalds-menu` | List one McDonald's menu category's items |
| `GET` | `/mcdonalds/restaurant-menu` | `mcdonalds-restaurant-menu` | Get one McDonald's restaurant's priced menu |
| `GET` | `/mcdonalds/restaurants` | `mcdonalds-restaurants` | Find McDonald's restaurants near a location |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-mcdonalds)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=mcdonalds-java-api-docs)
