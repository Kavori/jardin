---
name: jardin-standard-sql-tables
description: "The recommended rules for SQL tables, keys, constraints and migrations, with the conditions for another choice. Use it when a repository has no written rule for its schema, or before a first migration."
---

# Default standard: SQL tables and migrations

These are recommendations, and not one fixed text. The rule that the schema already follows comes first. Paths in this file are relative to its folder.

Before you recommend, read `../jardin-conventions/references/principle-boundary-discipline.md`, `../jardin-conventions/references/principle-type-system-discipline.md`, `../jardin-conventions/references/principle-model-the-domain.md` and `../jardin-conventions/references/principle-minimize-reader-load.md`. For the method and the form of the file, read `../jardin-conventions/SKILL.md`.

When a person called you alone, read `../jardin/references/alone.md` first: report the rule that you found and your recommendation for each point, and wait for a yes.

## When the topic exists

The repository owns tables in a relational database. A repository with only a document store, or one that reads a schema of another team, does not have the topic.

Lines 2, 5 and 11 give the forms of PostgreSQL. For another database, take the same intent, find its form in the documentation of that product, and name the page in the file.

## The recommendations

| # | Usual choice | Another choice fits better when | Then |
|---|---|---|---|
| 1 | Names are lowercase letters, digits and underscores, with no quotes, no reserved word and no type prefix. Table names have one form, singular or plural. A referencing column is `<referenced table, singular>_id` | The mapping tool of the stack generates other names and the team never writes SQL | The names of the tool, written here with one example |
| 2 | Every table has a primary key. A new key is a surrogate: a 64-bit identity (PostgreSQL: not `serial`). A natural key that the domain makes unique gets a UNIQUE constraint | Clients create ids offline, several databases create rows, or an id in a URL must not show a count | A UUID, version 7 where the stack supports it |
| 3 | Every reference to a row of another table is a FOREIGN KEY with an action on delete that fits that relationship, and an index that starts with its columns | The target is in another database, or the table is a log that must keep the reference after the deletion | No foreign key, and a line that says who keeps the reference true |
| 4 | A column is NOT NULL unless the change can state what null means. A DEFAULT exists only where one value is right for every row that omits it | The mapping tool of the stack writes every column as nullable, and the team keeps that | The rule in the code, and a line that names the check |
| 5 | A point in time is an absolute instant (PostgreSQL `timestamptz`). Money and exact quantities are an exact decimal or integer minor units, never a float or a money type, with the currency in a column when more than one is possible. A limit on text is a constraint chosen on purpose (PostgreSQL: `text` with CHECK, not `char(n)`) | The value is a date with no time, or a local time such as an opening hour | `date`, or a local time with the name of its time zone |
| 6 | A closed set of values is a CHECK when the set is fixed, or a lookup table with a foreign key when it can change. No native ENUM type | The code generator of the stack makes its types from an ENUM, and values are only added | A native ENUM, with a line on how a value is removed |
| 7 | Ranges, formats and uniqueness that the data must obey are constraints in the database. CHECK constraints and indexes have names in one pattern | A rule needs data outside the row, or it changes often | The rule in the code, at the one place that writes |
| 8 | No list of values in one column, no reference whose target table is named in a type column, no entity-attribute-value table, no single-table or product table inheritance. Many-to-many is a junction table with two foreign keys and a key over the pair. Subtypes are their own tables | The subtypes differ in one or two columns and are always read together | One table with a CHECK that ties each kind to its columns |
| 9 | A JSON column holds a document that is read and written whole, in the binary JSON type where there is one, with a size limit. A field that a query filters, joins or constrains is a column | The database has no JSON type, or the document is large and rarely read | A file in the object storage, and its address in a column |
| 10 | A migration works while the previous release runs. To rename, drop or change the type of a column in use takes separate deploys: add, write both, backfill, move reads, stop writes, drop | The product stops for each release, and its users accept it | One step, and a line that says that the product stops |
| 11 | On a table with data, a migration sets a short lock timeout, builds indexes without blocking writes (PostgreSQL: `CONCURRENTLY`, outside a transaction), adds a foreign key or a CHECK unvalidated and validates it later (PostgreSQL: `NOT VALID`), and backfills in batches outside the schema transaction | Every table is small and will stay small, for example a tool for one team | Plain statements, and the number of rows at which this line returns |
| 12 | Every schema change is a new migration file of the repository's tool, with a step down or a stated reason why it cannot be reversed | The framework derives the schema from the models, and no person writes migrations | The command that creates the migration, and a review of its output |

The two columns on the right are judgement. Read them with the facts of the repository.

## Signals of an existing rule, strongest first

1. A section on the database in the instruction file or in the documents, or a decision record on the schema.
2. A linter for SQL or for migrations, in its configuration or in CI.
3. Helpers in the migration code that enforce a rule, for example for an index that does not block writes.
4. A consistent schema. Count, from the schema or from the migrations, how many tables follow each form: names, type and name of the key, reference columns, type for time, names of constraints. A form that nearly all of them follow is a rule, also with few tables. `../jardin-conventions/SKILL.md` gives the numbers.

With signal 1 or 2, the repository keeps its rule, and you recommend only for the lines that it does not cover. With signal 4 alone, write the observed rule. With no table, recommend the choices that fit this repository. With mixed forms, report each form with its count, and recommend one for new tables. These thresholds are estimates.

## What only the repository can decide

Propose an answer for each one that applies, and record the decision in the file. What exists comes first: the proposed answer is for a repository with no choice yet.

| Decision | Proposed answer |
|---|---|
| The database product and its lowest version | The version that production runs |
| Singular or plural table names | The form of most tables. In a new schema: plural |
| The type and the name of the key | `id`, a 64-bit identity |
| Soft or hard deletion, retention, history tables | Hard deletion, until a law or a feature needs the history |
| Audit columns | The time of creation and of the last update |
| The pattern for the names of constraints and indexes | `<table>_<columns>_<kind>` |
| The form of a closed set, where line 6 permits more than one | CHECK |
| Money as a decimal or as integer minor units | Integer minor units with one currency column |
| The migration tool, whether migrations run before or after a deploy, and their time limit | The tool that exists, before the deploy, 5 minutes |
| Tenancy columns, a schema per module, partitions, collation, text without case | None, until the product needs one |

The action on delete is a decision for each relationship. Line 3 only requires that somebody chose it.

## The file

Write `docs/standards/sql-tables.md` with the 12 lines and their numbers, the source of each line, and these two lines, adapted as `../jardin-conventions/SKILL.md` says:

```markdown
Test: read the migration as if the previous release still runs and the largest table it touches holds ten million rows. It fails if a query of the previous release would error, or if a statement blocks writes while it scans or rewrites that table.
Weight: a breach of lines 2, 3, 5, 8, 10, 11 or 12 blocks, and so does a migration that fails the test. A breach of only lines 1, 4, 6, 7 or 9 goes to the list of improvements.
```

The weight follows the cost of a later correction. A missing key, a wrong type for time or money, a polymorphic reference or a lock on a large table costs a data migration or an outage. A name costs one small change.

Source: the default standard for SQL tables of Crisol 1.0.0. The conditions are new in Jardin 1.0.0.
