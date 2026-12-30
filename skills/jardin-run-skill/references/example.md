# Example of a run skill

This is the run skill of `tablon`, an invented notice board with a web page, an HTTP API, PostgreSQL and a sign-in. Take its form, and none of its facts.

```markdown
---
name: run-tablon
description: "Set up, start, check, test and operate tablon, and show evidence of a change. Use it before you change the code, and to verify a change on the running product."
---

# Run tablon

A notice board: a web page and an HTTP API in one process, with PostgreSQL.

## Setup

Installed before: Node 24, and the programs of PostgreSQL 17.

`npm run setup` takes about 40 s. It installs the packages, starts the local services, and creates the tables, the data and the users. It can run again at any time.

| Service | Local substitute | Start | Health check |
|---|---|---|---|
| PostgreSQL | A cluster in `.local/pg` of this worktree | `npm run services:start` | `npm run services:check` |
| E-mail | `scripts/mail-catcher.ts`, which keeps each message | `npm run services:start` | `npm run services:check` |

## Start

- `mkdir -p .local; node src/main.ts > .local/start.log 2>&1 & echo $! > .local/start.pid` starts it and records its process id. Do not use `npm start` in the background: a stop of `npm` leaves the server. Each worktree has its own port, and `npm run -s port` prints it.
- Health: `curl -f "http://localhost:$(npm run -s port)/health"` prints `{"ok":true}`.
- Stop: `kill "$(cat .local/start.pid)"`. The services continue until the cleanup.

## Check

- Lint: `npm run lint`. One file: `npm run lint -- core/publish.ts`.
- Types: `npm run types`. It has no form for one file.

## Test

- Suite: `npm test`, 42 tests, 6 s. It creates and removes its own database.
- One test: `npm test -- test/publish.test.ts`.
- End-to-end: `npm run e2e`, 2 journeys, 25 s. It starts the product by itself. One journey: `npm run e2e -- e2e/publish.spec.ts`.

After you change code, check that the tests notice a fault. In a throwaway worktree, change one condition, value or effect in the lines that you touched, run `npm test`, and revert. Do this for each decision that you changed. When no test fails, add one, or write the reason why the change has no effect that a user sees.

## Operate

Use the server `playwright` of `.mcp.json`.

| User | Password | Role |
|---|---|---|
| `member@example.test` | `tablon-local` | Reads |
| `editor@example.test` | `tablon-local` | Reads and publishes |

Example, a published notice:

1. Open `/sign-in`, and sign in as `editor@example.test`.
2. Open "New notice", write the title "Water off on Friday", and press "Publish".
3. The board shows the notice first, with today's date.
4. Sign in as `member@example.test`. The board shows the notice, and there is no "New notice".

## Evidence

Write to `.evidence/<branch>/`, which git ignores. Capture the page before and after the action. For an effect that no page shows, add the row or the message:

- `npm run -s db -- "select id, title from notices order by id desc limit 1"`
- `npm run -s mail:last`

Attach the files to the merge request.

## Cleanup

1. Stop the product, as in "Start". Do this first, because `.local` holds its process id.
2. `npm run services:stop` stops the services of this worktree.
3. `rm -r .local` removes their data. Keep `.evidence/`.

## Do not run

`npm run release` publishes to production.

## Known pitfalls

- After a change in `db/migrations/`, run `npm run setup` again. Without it, the start fails with `relation does not exist`.
- The first `npm run e2e` on a machine downloads a browser, which takes about 2 minutes.
```
