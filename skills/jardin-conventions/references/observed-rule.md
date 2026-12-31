# Example of an observed rule

This is a file of `tablon`, an invented notice board. Take its form, and none of its facts.

```markdown
# SQL tables and migrations

1. Names are lowercase letters, digits and underscores, with no quotes, no reserved word and no type prefix. Table names are plural: `notices`, `notice_tags`. A referencing column is `<singular>_id`.
2. Every table has the key `id bigint generated always as identity`. A natural key that the domain makes unique also has a UNIQUE constraint.
3. Every reference is a foreign key with an action on delete, and with an index that starts with its columns.
4. A column is NOT NULL, unless the migration says in one line what null means. A DEFAULT exists only where one value is right for every row that omits it.
5. A point in time is `timestamptz`. The board holds no money: a first amount is integer minor units with a currency column, and never a float or a money type. Text is `text`, and not `char(n)`. A limit is a CHECK.
6. A closed set is a CHECK when it is fixed, and a lookup table when it can change. No ENUM type.
7. Ranges, formats and uniqueness that the data must obey are constraints in the database. Constraints and indexes are named `<table>_<columns>_<kind>`, for example `notices_author_id_idx`.
8. No list of values in one column, no reference whose target table is named in a type column, no entity-attribute-value table, and no single-table or product table inheritance. Many-to-many is a junction table with two foreign keys and a key over the pair, as `notice_tags`. Subtypes are their own tables.
9. Not applicable: no table has a JSON column. The first one brings this line back.
10. A migration works while the previous release runs. To rename, drop or change the type of a column in use takes separate deploys: add, write both, backfill, move reads, stop writes, drop.
11. On a table with data: a short lock timeout, `CREATE INDEX CONCURRENTLY` outside a transaction, and `NOT VALID` with a later validation. A backfill runs in batches, outside the transaction of the schema change.
12. A change of the schema is a new file from `npm run migration:new`, with a step down or a reason why there is none.

Test: read the migration as if the previous release still runs and `notices` has ten million rows. It fails if a query of the previous release would error, or if a statement blocks writes while it reads or writes that whole table.
Weight: a breach of lines 2, 3, 5, 8, 10, 11 or 12 blocks, and so does a migration that fails the test. Line 9 does not apply. A breach of only lines 1, 4, 6 or 7 goes to the list of improvements.

## Decisions

- PostgreSQL 17 or later.
- Hard deletion. The table `notice_log` keeps the history.
- Migrations run before the deploy, with a limit of 5 minutes.

## Old code

`sessions` has a `uuid` key and one `timestamp` column. Do not copy it.
```

## Its source, in the report

The file names no source. The report gave it to the maintainer, who confirmed the observed lines and accepted the others:

```markdown
Observed in the 12 tables of `migrations/` on 2026-12-29: lines 1 (12 of 12), 2 (11 of 12), 3 (9 of 9 references, few cases), 5 (21 of 22 columns) and 7 (14 of 15 constraints). Recommended by Jardin 1.3.0, for your decision: lines 4, 6 and 8 to 12. Reason for 10 and 11: the last three releases ran next to the old one for some minutes, and the table `notices` has 4 million rows. Reason for 4, 6, 8, 9 and 12: no migration shows a choice, and two people review each other, so one written form saves a discussion.
```

## What makes it useful

- Each line keeps every clause of the standard, so a review can cite it.
- Each line can be true or false for one migration.
- The report says which lines the code shows, and which ones wait for a decision. The file holds only the rule.
- The old table that breaks the rule is named, because an agent copies the nearest example.
