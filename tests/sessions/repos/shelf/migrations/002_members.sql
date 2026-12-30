create table members (
  id bigint generated always as identity primary key,
  email varchar(254) not null,
  name varchar(120) not null,
  created_at timestamptz not null default now()
);
