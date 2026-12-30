import { createServer } from "node:http";

const page = `<!doctype html><title>Signal</title><h1>Signal</h1>
<button onclick="this.nextElementSibling.textContent = 'Red'">Change</button><output>Green</output>`;
const server = createServer((_, response) => response.setHeader("content-type", "text/html").end(page));
server.listen(process.env.PORT ?? 0, () => console.log(`ready on http://localhost:${server.address().port}`));
