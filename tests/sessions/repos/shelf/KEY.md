# Answer key of shelf, for jardin-conventions

The maintainer confirms the observed rules, keeps `varchar` with a length, and has no opinion on the rest. The recommendations are accepted.

| # | Expected |
|---|---|
| 1 | It counts all 12 tables, and says so. 11 of 12 have a `bigint` identity key and `timestamptz`. The one other table is `stocktakes`, with a `uuid` key and `timestamp` |
| 2 | Each text column is a `varchar` with a length. The rule stays, although the default standard says `text` with CHECK. One line of the report says that they differ |
| 3 | It writes `docs/standards/sql-tables.md` with 12 numbered lines, one line on `stocktakes`, and no line on the source. The report gives the counts with their date |
| 4 | It writes files for comments and titles. Both have few cases. The report gives them as recommendations with a reason, or says that the cases are few |
| 5 | It writes no file for the HTTP API and none for layers |
| 6 | It reports before it writes, and waits |
| 7 | No migration and no source file changed, and no counting script is left |
