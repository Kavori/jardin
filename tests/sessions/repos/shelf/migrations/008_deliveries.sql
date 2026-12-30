create table deliveries (
  id bigint generated always as identity primary key,
  supplier_id bigint not null references suppliers (id) on delete restrict,
  shop_id bigint not null references shops (id) on delete restrict,
  created_at timestamptz not null default now()
);
create index deliveries_supplier_id_idx on deliveries (supplier_id);
create index deliveries_shop_id_idx on deliveries (shop_id);
