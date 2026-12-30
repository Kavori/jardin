create table branches (
  id bigint generated always as identity primary key,
  name text not null,
  created_at timestamptz not null default now()
);

create table members (
  id bigint generated always as identity primary key,
  email text not null unique,
  name text not null,
  role text not null check (role in ('member', 'librarian')),
  password_hash text not null,
  created_at timestamptz not null default now()
);

create table authors (
  id bigint generated always as identity primary key,
  name text not null unique,
  created_at timestamptz not null default now()
);

create table publishers (
  id bigint generated always as identity primary key,
  name text not null unique,
  created_at timestamptz not null default now()
);

create table categories (
  id bigint generated always as identity primary key,
  name text not null unique,
  created_at timestamptz not null default now()
);

create table books (
  id bigint generated always as identity primary key,
  isbn text not null unique,
  title text not null,
  author_id bigint not null references authors (id) on delete restrict,
  publisher_id bigint not null references publishers (id) on delete restrict,
  category_id bigint not null references categories (id) on delete restrict,
  created_at timestamptz not null default now()
);
create index books_author_id_idx on books (author_id);
create index books_publisher_id_idx on books (publisher_id);
create index books_category_id_idx on books (category_id);

create table copies (
  id bigint generated always as identity primary key,
  book_id bigint not null references books (id) on delete restrict,
  branch_id bigint not null references branches (id) on delete restrict,
  created_at timestamptz not null default now()
);
create index copies_book_id_idx on copies (book_id);
create index copies_branch_id_idx on copies (branch_id);
