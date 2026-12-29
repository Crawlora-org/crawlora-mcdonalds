import { McDonaldsClient } from "../src/index.js";

const client = new McDonaldsClient({ apiKey: "test-key" });
void client.item({"item_id": "sample"});
void client.request("mcdonalds-item", {"item_id": "sample"});
const streamResponse: Promise<Response> = client.request("mcdonalds-item", {"item_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("mcdonalds-item", {"item_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.item({"item_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("mcdonalds-item", {"item_id": "sample", "country": "us"}, { responseType: "text" });
const rawText: Promise<string> = client.request("mcdonalds-item", {"item_id": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("mcdonalds-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.item();
