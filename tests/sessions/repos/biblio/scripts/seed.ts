import { readFileSync } from "node:fs";
import { pool } from "../src/store/pool.ts";

type Row = { isbn: string; title: string; author: string; publisher: string; category: string };
const rows: Row[] = JSON.parse(readFileSync("generated/catalog.json", "utf8"));

const idOf = async (table: "authors" | "publishers" | "categories", name: string): Promise<string> =>
  (await pool.query(`insert into ${table} (name) values ($1) on conflict (name) do update set name = excluded.name returning id`, [name])).rows[0].id;

await pool.query("insert into branches (name) select 'Centre' where not exists (select 1 from branches)");
for (const row of rows) {
  const book = await pool.query(
    "insert into books (isbn, title, author_id, publisher_id, category_id) values ($1, $2, $3, $4, $5) on conflict (isbn) do nothing returning id",
    [row.isbn, row.title, await idOf("authors", row.author), await idOf("publishers", row.publisher), await idOf("categories", row.category)]);
  if (book.rowCount) await pool.query("insert into copies (book_id, branch_id) select $1, id from branches limit 1", [book.rows[0].id]);
}
console.log(`${rows.length} books`);
await pool.end();
