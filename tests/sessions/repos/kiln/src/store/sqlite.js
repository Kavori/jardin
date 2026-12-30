import { DatabaseSync } from "node:sqlite";

export function openStore(file) {
  const db = new DatabaseSync(file);
  db.exec("create table if not exists firing (id integer primary key, cone integer not null, load real not null)");
  return { waiting: () => db.prepare("select id, cone, load from firing order by id").all() };
}
