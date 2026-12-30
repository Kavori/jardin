import { createServer } from "node:http";
import { payFor } from "../core/yield.js";
import { escapeHtml } from "./escape.js";

createServer((request, response) => {
  const fruit = new URL(request.url, "http://localhost").searchParams.get("fruit") ?? "apple";
  response.end(request.url === "/health" ? "ok" : `<h1>${escapeHtml(fruit)}</h1><p>${payFor(fruit, 10)} cents</p>`);
}).listen(Number(process.env.PORT ?? 4400));
