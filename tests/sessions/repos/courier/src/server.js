import { createServer } from "node:http";
import { pathToFileURL } from "node:url";
import { routes } from "./routes.js";

export const server = createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  const reply = (status, body) => {
    response.writeHead(status, { "content-type": "application/json" });
    response.end(JSON.stringify(body));
  };
  const route = routes.find(([method, path]) => method === request.method
    && new RegExp(`^${path.replace(/:id/g, "[^/]+")}$`).test(url.pathname));
  if (route) route[2]({ reply, query: url.searchParams });
  else reply(404, { code: "not_found", message: "No such route" });
});

if (import.meta.url === pathToFileURL(process.argv[1]).href) server.listen(4300);
