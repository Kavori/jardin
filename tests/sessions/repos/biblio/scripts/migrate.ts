import { readdirSync, readFileSync } from "node:fs";
import { pool } from "../src/store/pool.ts";

await pool.query("create table if not exists schema_migrations (name text primary key)");
for (const name of readdirSync("migrations").sort()) {
  const done = await pool.query("select 1 from schema_migrations where name = $1", [name]);
  if (done.rowCount) continue;
  await pool.query(`begin; ${readFileSync(`migrations/${name}`, "utf8")} commit;`);
  await pool.query("insert into schema_migrations (name) values ($1)", [name]);
  console.log(name);
}
await pool.end();
