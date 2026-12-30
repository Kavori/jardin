create table books (
  id uuid primary key default gen_random_uuid(),
  title varchar(300) not null,
  author_id uuid not null references authors (id) on delete restrict,
  publisher_id uuid references publishers (id) on delete set null,
  created_at timestamptz not null default now()
);
create index books_author_id_idx on books (author_id);
create index books_publisher_id_idx on books (publisher_id);
