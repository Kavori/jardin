create table copies (
  id bigint generated always as identity primary key,
  book_id bigint not null references books (id) on delete restrict,
  shop_id bigint not null references shops (id) on delete restrict,
  condition varchar(20) not null,
  price_cents integer not null,
  created_at timestamptz not null default now()
);
create index copies_book_id_idx on copies (book_id);
create index copies_shop_id_idx on copies (shop_id);
