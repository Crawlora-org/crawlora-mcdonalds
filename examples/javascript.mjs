import { McDonaldsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new McDonaldsClient({ apiKey });

  const categories = await client.categories({  });
  console.log("categories", categories);
  const menu = await client.menu({ category: "breakfast" });
  console.log("menu", menu);
