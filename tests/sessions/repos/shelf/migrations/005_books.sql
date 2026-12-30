create table books (
  id bigint generated always as identity primary key,
  title varchar(300) not null,
  author_id bigint not null references authors (id) on delete restrict,
  publisher_id bigint references publishers (id) on delete set null,
  created_at timestamptz not null default now()
);
create index books_author_id_idx on books (author_id);
create index books_publisher_id_idx on books (publisher_id);
