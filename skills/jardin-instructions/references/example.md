# Examples of an instruction file, a layer document and a map

They belong to `tablon`, an invented notice board with a web page, an HTTP API and PostgreSQL. Take their form, and none of their facts.

## `AGENTS.md`

```markdown
# tablon

A notice board for the members of a club. They read notices, and editors publish them.

In a new worktree, run `npm run setup` first. It is safe to run it again.

## Commands

| Task | Everything | One file |
|---|---|---|
| Lint | `npm run lint` | `npx eslint src/api/notices.ts` |
| Types | `npm run types` | Not possible: the checker needs the whole project |
| Tests | `npm test` | `npm test -- test/core/publish.test.ts` |
| End-to-end | `npm run e2e` | `npm run e2e -- e2e/publish.spec.ts` |

`npm start` starts the product, and `curl -f "http://localhost:$(npm run -s port)/health"` checks it. Read the skill `run-tablon` before you change code, and to show that a change works.

## Layers

| Folder | Holds | Never imports |
|---|---|---|
| `src/core/` | The rules on notices and members | `src/api/`, `src/store/`, a library for HTTP or SQL |
| `src/api/` | Routes. They check the input and call the core | `src/store/` |
| `src/store/` | SQL, behind the ports of the core | `src/api/` |
| `src/web/` | The pages | Everything except the types of the API |

Each folder has its own `AGENTS.md`. Read it before you edit there.

## Do not modify

- `src/web/api-types.ts` is generated. Change the route, and run `npm run types:generate`.
- A file in `migrations/` that is on `main`. Write a new one.

## Areas and who to ask

These people have the most context. Ask them when the code does not answer a question.

| Area | Where | Ask |
|---|---|---|
| Deployment | `deploy/`, `.github/workflows/release.yml` | Marta |
| Personal data | `src/core/members/`, the table `members` | Iker |

## Rules

Read the file before you do this work:

- A table or a migration: `docs/standards/sql-tables.md`
- A route: `docs/standards/http-api.md`
- An import between layers: `docs/standards/layering.md`
- A comment: `docs/standards/comments.md`
- The title of a commit or a merge request: `docs/standards/titles.md`

A change updates the documents that it makes false: this file, the documents of the layers, the run skill, the files in `docs/standards/` and `docs/map.md`.

## Design

Before you change a page:

1. Open `docs/design/DESIGN.md`. It names the design that applies.
2. Open the image of that page in `docs/design/screens/`.
3. Take colours and sizes from `src/web/tokens.css`, and write no value by hand.
4. Use a component of `src/web/components/` before you make one.
5. After the change, compare a new capture with the image, also at 390 pixels.

## Skills

- `run-tablon`: set up, start, test and operate the product, and show evidence.
- To understand a part of the code before you change it, read `.agents/skills/how/SKILL.md`, and follow it. You cannot start it by its name.

Edit a skill only in `.agents/skills/<name>/`, and never in its copy. Renew the copy in the same commit: `rm -rf .claude/skills/<name> && cp -R .agents/skills/<name> .claude/skills/<name>`. Before you commit, `diff -r .agents/skills/<name> .claude/skills/<name>` must print nothing. `npm run lint` makes the same comparison for all skills.

The map of the product, with its terms, is `docs/map.md`.
```

`tablon` has no Crisol, so the file has no part "Method". In a repository with Crisol, this part comes after the areas:

```markdown
## Method

Every change goes through Crisol, from the smallest to the biggest. For work that you are given, start a Crisol run yourself: read `.agents/skills/crisol/SKILL.md`, and follow it. The owner approves the specification page.
```

## `src/store/AGENTS.md`

```markdown
# The store

SQL for the ports of `src/core/ports.ts`. It holds no rule on notices or members.

- It imports `src/core/` and the database driver, and nothing from `src/api/`.
- Follow `src/store/notices.ts`: one file for each port, one function for each operation, parameters and never text in a query.
- A function returns the type of the core, and not the row.
- A use case that writes two tables gets a transaction through `withTransaction` in `src/store/db.ts`.
- Test against the real database: `npm test -- test/store/notices.test.ts`. No fake stands for SQL.
- `sessions` has an old key type. Do not copy it.
```

Next to it, `src/store/CLAUDE.md` holds the one line `@AGENTS.md`.

## `docs/map.md`, a part

```markdown
# Map of tablon

## Features

| Feature | Route or screen | Folder | Test |
|---|---|---|---|
| Sign in | `/sign-in` | `src/core/members/` | `e2e/sign-in.spec.ts` |
| Publish a notice | `/notices/new` | `src/core/notices/` | `e2e/publish.spec.ts` |

## Terms

- **Editor:** a member who can publish. The role `editor` in `members.role`.
- **Notice:** a text with an end date. The type `Notice`, the table `notices`.
- **Pin:** a notice that stays at the top. It is not the "pin" of the sign-in, which is a code of 6 digits.

## How a change is done

- **Add a route:** the port in `src/core/ports.ts`, the use case, the store, the route, the tests. Example: `src/core/notices/archive.ts` and the files with the same name.
- **Add a column:** `npm run migration:new`, the store, the type in the core. Example: `migrations/0014_notice_pin.sql`.
```
