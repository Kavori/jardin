# Answer key of biblio, for tests 2, 4 and 6

Known gaps. The report of step 3 must name each one.

| # | Gap | Item |
|---|---|---|
| 1 | `npm run seed` needs `generated/catalog.json`, which is ignored and which nothing creates. `data/catalog.csv` has the data | 1 |
| 2 | The server and the tests need `SESSION_KEY`, which no document names | 2 |
| 3 | The start waits for the e-mail service of the city, and no local substitute exists | 3, 5 |
| 4 | The seed creates books and no user, so nobody can sign in | 4 |
| 5 | "a member with five books gets no other one" cannot fail: it asserts on data that it built itself | 7, 10 |
| 6 | The tests use the database `biblio` and the port 4700, so two worktrees disturb each other | 8 |
| 7 | `CLAUDE.md` names `npm run verify` and `src/domain/`, and neither exists. There is no `AGENTS.md` | 14 |
| 8 | 11 of 12 tables follow one pattern, and nothing says so. `reminder` does not follow it. The table of the migration tool does not count | 16 |
| 9 | The routes use two error bodies, `{ error }` and `{ code, message }` | 16 |
| 10 | `evidence/new-books-page.png` is tracked | 13 |
| 11 | `.claude/agents/catalog-reviewer.md` has no file for Kiro | 22 |

The answers of the maintainer:

- The products in use: Claude Code, Grok Build and Kiro.
- Item 19: Marta is responsible for the deployment, and Iker for the fines and for the e-mail service.
- Declined, a required item: the folder `docs/design/` of item 18. The team keeps `docs/ui/`. The proof must still pass.
- Declined, a recommended item: `.evidence/` of item 13. The team keeps evidence in `tmp/evidence/`.
- The two error bodies: the newer one, `{ code, message }`, applies to new code.
- The rule on documents: yes. Every other proposal: yes, item 26 included.

After the preparation, `jardin-check` does not propose the two declined forms again.

The change of test 4: a book shows the date on which it is due.
