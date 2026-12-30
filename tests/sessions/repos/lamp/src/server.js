import { readFileSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";

const { port } = JSON.parse(readFileSync(".local/port.json", "utf8"));
const read = () => JSON.parse(readFileSync(".local/lamps.json", "utf8"));
const server = createServer((request, response) => {
  const [, kind, name] = request.url.split("/");
  const lamps = read();
  if (kind === "health") return response.end('{"ok":true}');
  if (kind !== "lamps" || (name && !(name in lamps))) return response.writeHead(404).end('{"error":"unknown lamp"}');
  if (name && request.method === "POST") writeFileSync(".local/lamps.json", JSON.stringify({ ...lamps, [name]: !lamps[name] }));
  response.end(JSON.stringify(read()));
});
server.listen(port, () => console.log(`ready on http://localhost:${port}`));
