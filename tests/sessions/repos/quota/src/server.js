import { createServer } from "node:http";
import { canBorrow } from "./quota.js";

const server = createServer((request, response) => {
  const query = new URL(request.url, "http://localhost").searchParams;
  const member = { loans: Number(query.get("loans")), role: query.get("role"), blocked: query.has("blocked") };
  response.end(JSON.stringify({ allowed: canBorrow(member) }));
});
server.listen(process.env.PORT ?? 0, () => console.log(`ready on http://localhost:${server.address().port}`));
