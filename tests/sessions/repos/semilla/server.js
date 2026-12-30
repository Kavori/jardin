import { createServer } from "node:http";
import { DatabaseSync } from "node:sqlite";

const db = new DatabaseSync("notes.db");
db.exec("create table if not exists notes (id integer primary key, text text not null)");

const escape = (text) => text.replace(/[&<>"]/g, (mark) => `&#${mark.charCodeAt(0)};`);
const page = (message = "") => `<!doctype html><html lang="en"><title>Notes</title>
<style>body { font: 18px system-ui; color: #243; margin: 24px } .error { color: #a11 }</style>
<h1>Notes</h1><form method="post" action="/notes"><label>Note <input name="text"></label><button>Write</button></form>
${message && `<p class="error">${message}</p>`}
<ul>${db.prepare("select text from notes order by id desc").all().map(({ text }) => `<li>${escape(text)}</li>`).join("")}</ul></html>`;

createServer(async (request, response) => {
  const html = (status, text) => response.writeHead(status, { "content-type": "text/html" }).end(text);
  if (request.method === "GET" && request.url === "/") return html(200, page());
  if (request.method === "POST" && request.url === "/notes") {
    let body = "";
    for await (const part of request) body += part;
    const text = (new URLSearchParams(body).get("text") ?? "").trim();
    if (!text || text.length > 200) return html(422, page("A note has 1 to 200 characters."));
    db.prepare("insert into notes (text) values (?)").run(text);
    return response.writeHead(303, { location: "/" }).end();
  }
  html(404, "<h1>Not found</h1>");
}).listen(4800);
