create table publishers (
  id bigint generated always as identity primary key,
  name varchar(120) not null,
  created_at timestamptz not null default now()
);
