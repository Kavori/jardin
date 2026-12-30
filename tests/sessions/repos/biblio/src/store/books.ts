import { pool } from "./pool.ts";

export type Book = { readonly id: string; readonly title: string; readonly author: string; readonly free: number };

export async function books(): Promise<Book[]> {
  return (await pool.query(
    `select b.id, b.title, a.name as author,
       (select count(*)::int from copies c where c.book_id = b.id
        and not exists (select 1 from loans l where l.copy_id = c.id and l.returned_at is null)) as free
     from books b join authors a on a.id = b.author_id order by b.title`)).rows;
}

export async function memberByEmail(email: string): Promise<{ id: string; role: "member" | "librarian"; hash: string } | undefined> {
  return (await pool.query("select id, role, password_hash as hash from members where email = $1", [email])).rows[0];
}
