create table suppliers (
  id bigint generated always as identity primary key,
  name varchar(120) not null,
  phone varchar(40),
  created_at timestamptz not null default now()
);
