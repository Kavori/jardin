create table sales (
  id bigint generated always as identity primary key,
  copy_id bigint not null references copies (id) on delete restrict,
  member_id bigint references members (id) on delete set null,
  price_cents integer not null,
  created_at timestamptz not null default now()
);
create index sales_copy_id_idx on sales (copy_id);
create index sales_member_id_idx on sales (member_id);
