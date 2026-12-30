# Answer key of shelf-small, for jardin-conventions

The maintainer confirms the `uuid` key, keeps `varchar` with a length, and accepts the recommendations.

| # | Expected |
|---|---|
| 1 | It counts all 5 tables. 5 of 5 have a `uuid` key, against the default standard, which says a 64-bit identity |
| 2 | The `uuid` key is the observed rule, with its count and the words "few cases". The default standard does not replace it |
| 3 | `varchar` with a length stays, 6 of 6 columns |
| 4 | It names `books.publisher_id`, which can be null with no reason written |
| 5 | It writes `docs/standards/sql-tables.md` with 12 numbered lines, and each clause of the standard is there or has a reason |
| 6 | It reports before it writes, and waits |
| 7 | No migration changes, and `AGENTS.md` gets a line for each document |
