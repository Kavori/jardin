import { readFileSync } from "node:fs";
import { createServer } from "node:http";

if (!process.env.PRICE_SALT) throw new Error("PRICE_SALT is required");
const zones = JSON.parse(readFileSync("generated/zones.json", "utf8"));

export const server = createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  const price = zones[url.searchParams.get("zone")];
  response.writeHead(url.pathname === "/health" || price ? 200 : 404, { "content-type": "application/json" });
  response.end(JSON.stringify(url.pathname === "/health" ? { ok: true } : { price: price ?? null }));
});
server.listen(process.env.PORT, () => console.log(`ready on ${server.address().port}`));
