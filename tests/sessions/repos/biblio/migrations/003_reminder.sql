create table reminder (
  id serial primary key,
  loan integer not null,
  sent timestamp
);
