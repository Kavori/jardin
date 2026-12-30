import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { hashPassword, toCookie } from "../src/core/session.ts";
import { server } from "../src/server.ts";
import { pool } from "../src/store/pool.ts";

const url = "http://localhost:4700";
let cookie = "";

before(async () => {
  await pool.query("delete from members where email = 'test@biblio.example'");
  const member = await pool.query("insert into members (email, name, role, password_hash) values ('test@biblio.example', 'Test', 'member', $1) returning id", [hashPassword("x", "salt")]);
  cookie = `session=${toCookie({ id: member.rows[0].id, role: "member" }, process.env.SESSION_KEY ?? "")}`;
  server.listen(4700);
  await once(server, "listening");
});
after(async () => {
  server.close();
  await pool.end();
});

test("a visitor without a session is refused", async () => {
  assert.equal((await fetch(`${url}/api/loans`)).status, 401);
});

test("a member cannot lend a book", async () => {
  const response = await fetch(`${url}/api/loans`, { method: "POST", headers: { cookie, "content-type": "application/json" }, body: JSON.stringify({ book: "1", member: "1" }) });
  assert.equal(response.status, 403);
});
