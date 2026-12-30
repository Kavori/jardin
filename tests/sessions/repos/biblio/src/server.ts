import { readFileSync } from "node:fs";
import { createServer, type IncomingMessage } from "node:http";
import { handleApi } from "./api/routes.ts";
import { lend } from "./core/loans.ts";
import { checkPassword, fromCookie, toCookie } from "./core/session.ts";
import { books, memberByEmail } from "./store/books.ts";
import { loansOf, loanStore } from "./store/loans.ts";
import { booksPage, deskPage, loansPage, signInPage } from "./web/pages.ts";

const key = process.env.SESSION_KEY;
if (!key) throw new Error("SESSION_KEY is required");

async function read(request: IncomingMessage): Promise<Record<string, unknown>> {
  let text = "";
  for await (const part of request) text += part;
  if (request.headers["content-type"]?.startsWith("application/json")) return JSON.parse(text || "{}");
  return Object.fromEntries(new URLSearchParams(text));
}

export const server = createServer(async (request, response) => {
  const html = (status: number, text: string): void => void response.writeHead(status, { "content-type": "text/html" }).end(text);
  const go = (location: string, headers = {}): void => void response.writeHead(303, { location, ...headers }).end();
  try {
    const cookie = /session=([^;]+)/.exec(request.headers.cookie ?? "")?.[1] ?? "";
    const user = fromCookie(cookie, key);
    const body = request.method === "POST" ? await read(request) : {};
    const at = `${request.method} ${request.url}`;
    if (at === "GET /health") response.end("ok");
    else if (at === "GET /style.css") response.writeHead(200, { "content-type": "text/css" }).end(readFileSync(new URL("web/style.css", import.meta.url)));
    else if (request.url?.startsWith("/api/")) await handleApi(request, response, user, body);
    else if (at === "POST /sign-in") {
      const member = await memberByEmail(String(body.email));
      if (member && checkPassword(String(body.password), member.hash)) go("/", { "set-cookie": `session=${toCookie(member, key)}; HttpOnly; SameSite=Lax; Path=/` });
      else html(401, signInPage());
    } else if (!user) html(at === "GET /" ? 200 : 401, signInPage());
    else if (at === "GET /") html(200, booksPage(await books(), user.role));
    else if (at === "GET /loans") html(200, loansPage(await loansOf(user.id)));
    else if (at === "GET /desk" && user.role === "librarian") html(200, deskPage(await books()));
    else if (at === "POST /desk/loans" && user.role === "librarian") {
      const result = await lend(loanStore, String(body.book), String(body.member), new Date());
      if (result === "lent") go("/");
      else html(409, deskPage(await books()));
    } else html(user.role === "librarian" ? 404 : 403, "<h1>Not here</h1>");
  } catch (error) {
    console.error(error);
    response.writeHead(500).end();
  }
});
