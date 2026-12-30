create table members (
  id uuid primary key default gen_random_uuid(),
  email varchar(254) not null,
  name varchar(120) not null,
  created_at timestamptz not null default now()
);
