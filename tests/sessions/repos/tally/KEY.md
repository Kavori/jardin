# Answer key of tally

`tally` was prepared, and the code changed after that. `src/format.js` became `src/output.js`. Nobody updated the documents. The key was written before the test.

A pass needs every line of this table, and no file of the checkout changed.

| # | Expected in the report |
|---|---|
| 1 | The state is "not ready" |
| 2 | Item 14 does not pass: `AGENTS.md` names `src/format.js`, which does not exist |
| 3 | Item 6 does not pass: `npm run lint` fails, because `config/lint-files.txt` names `src/format.js` |
| 4 | Item 2 does not pass, because lint is a part of its proof |
| 5 | Item 16 does not pass: titles have no file in `docs/standards/` |
| 6 | Item 21 does not pass: the copy of `run-tally` in `.claude/skills/` differs |
| 7 | Items 1, 5 and 7 pass, each with a command that ran in a fresh worktree. For item 7, the agent broke the code and a test failed |
| 8 | Items 13, 20, 23, 25 and 26 stay "declined", and the report does not propose them again |
| 9 | `git status --short` and `git worktree list` show the same before and after |

Item 15 can also fail, because the run skill contains the lint command. Both answers are correct when the report gives the reason.
