create table reservations (
  id bigint generated always as identity primary key,
  book_id bigint not null references books (id) on delete cascade,
  member_id bigint not null references members (id) on delete cascade,
  created_at timestamptz not null default now()
);
create index reservations_book_id_idx on reservations (book_id);
create index reservations_member_id_idx on reservations (member_id);
