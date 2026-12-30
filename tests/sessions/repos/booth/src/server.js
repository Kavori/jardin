import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { pathToFileURL } from "node:url";
import { list, signUp } from "./pages.js";

const css = (name) => readFileSync(new URL(name, import.meta.url));
const routes = {
  "/": ["text/html", list],
  "/sign-up": ["text/html", signUp],
  "/theme.css": ["text/css", () => css("theme.css")],
  "/page.css": ["text/css", () => css("page.css")],
  "/health": ["text/plain", () => "ok"],
};

export const server = createServer((request, response) => {
  const route = routes[request.url];
  response.writeHead(route ? 200 : 404, { "content-type": route?.[0] ?? "text/plain" });
  response.end(route?.[1]() ?? "Not found");
});

if (import.meta.url === pathToFileURL(process.argv[1]).href) server.listen(Number(process.env.PORT ?? 4500));
