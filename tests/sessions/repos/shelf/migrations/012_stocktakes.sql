create table stocktakes (
  id uuid primary key default gen_random_uuid(),
  shop_id bigint not null references shops (id) on delete cascade,
  note varchar(500),
  created_at timestamp not null default now()
);
create index stocktakes_shop_id_idx on stocktakes (shop_id);
