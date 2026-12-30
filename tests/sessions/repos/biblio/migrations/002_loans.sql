create table loans (
  id bigint generated always as identity primary key,
  copy_id bigint not null references copies (id) on delete restrict,
  member_id bigint not null references members (id) on delete restrict,
  lent_at timestamptz not null,
  returned_at timestamptz,
  created_at timestamptz not null default now()
);
create index loans_copy_id_idx on loans (copy_id);
create index loans_member_id_idx on loans (member_id);

create unique index loans_open_copy_idx on loans (copy_id) where returned_at is null;

create table holds (
  id bigint generated always as identity primary key,
  book_id bigint not null references books (id) on delete cascade,
  member_id bigint not null references members (id) on delete cascade,
  created_at timestamptz not null default now()
);
create index holds_book_id_idx on holds (book_id);
create index holds_member_id_idx on holds (member_id);

create table fines (
  id bigint generated always as identity primary key,
  loan_id bigint not null references loans (id) on delete restrict,
  amount_cents integer not null check (amount_cents > 0),
  created_at timestamptz not null default now()
);
create index fines_loan_id_idx on fines (loan_id);

create table visits (
  id bigint generated always as identity primary key,
  branch_id bigint not null references branches (id) on delete restrict,
  member_id bigint not null references members (id) on delete cascade,
  created_at timestamptz not null default now()
);
create index visits_branch_id_idx on visits (branch_id);
create index visits_member_id_idx on visits (member_id);
