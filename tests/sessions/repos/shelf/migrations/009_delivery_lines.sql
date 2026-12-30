create table delivery_lines (
  id bigint generated always as identity primary key,
  delivery_id bigint not null references deliveries (id) on delete cascade,
  book_id bigint not null references books (id) on delete restrict,
  quantity integer not null,
  created_at timestamptz not null default now()
);
create index delivery_lines_delivery_id_idx on delivery_lines (delivery_id);
create index delivery_lines_book_id_idx on delivery_lines (book_id);
