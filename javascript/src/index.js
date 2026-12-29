import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class McDonaldsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-mcdonalds-js/0.1.0" });
    this["categories"] = (...args) => this.request("mcdonalds-categories", ...args);
    this["item"] = (...args) => this.request("mcdonalds-item", ...args);
    this["itemList"] = (...args) => this.request("mcdonalds-item-list", ...args);
    this["menu"] = (...args) => this.request("mcdonalds-menu", ...args);
    this["restaurantMenu"] = (...args) => this.request("mcdonalds-restaurant-menu", ...args);
    this["restaurants"] = (...args) => this.request("mcdonalds-restaurants", ...args);
  }
}

export { McDonaldsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default McDonaldsClient;
