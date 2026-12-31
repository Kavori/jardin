# The report

The report is one page in the conversation. It holds everything that the maintainer decides or does. You change nothing before they answer.

## The form

1. The state of the repository, with the number of required items that pass, and the words "Nothing is changed yet".
2. One line per item of `list.md`, with all 26 numbers: the item, the state, what you found, and the proposal. Name the command and its result where a command showed the state.
3. The rule for each topic that the repository has: the rule that the code follows, with its counts, or the rule that you recommend. The reason says why the rule fits this repository, and not only that it is well known. Only the report holds these counts and reasons as the source of a rule. No file of the repository gets a line for them.
4. The plan for the tests. With no test that can fail, it is the full plan of `../../jardin-tests/references/plan.md`. Then one line on CI: whether it executes the same test command, and how many tests it ran. Add no CI job.
5. Every change that you intend, as a list and not as a number: each new file, each edit, each file that moves or goes away, each tool with its scope.
6. What only a person can do, each with its command or its place. They do these steps during this stop. A step that requires an installed tool comes at the hand over.
7. The questions, each with a proposed answer. Always ask these:
   - who has the most context on each area that requires context beyond the code, so that an agent can ask them;
   - whether `AGENTS.md` gets the rule "A change updates the documents that it makes false", with the names of the documents;
   - with more than one product in the repository, which products get a run skill;
   - whether the maintainer accepts each proposal.

## The state and the proposal

| What you found | State | Proposal |
|---|---|---|
| Nothing | missing | The form of the list |
| The form of the list, and its proof passes | passes | None |
| Another form, or only a part, also when it works | in part | The form of the list in its place. Name what moves and what goes away |
| A false statement: a path that does not exist, a command that fails | in part | The correction, or the removal |
| A form that the maintainer declined, now or in `docs/preparation.md` | declined | None. The item passes when its proof passes |
| The condition of the level does not hold | not applicable | None |

These five states are the only ones. An item that waits for iteration 2 is "missing", and its proposal names iteration 2.

For the design of the code (item 16), another form is not a fault. The pattern of the code comes first.

## What only a person can do

- Place a secret, or create a test account or access to an outside service.
- Sign in to an agent product, and trust the folder in it. Always list the trust step for Grok Build: without trust, it reads neither `AGENTS.md` nor the skills of the repository.
- Approve the new servers of `.mcp.json` in Claude Code: after the merge, one time in the main checkout, and again in each separate clone. Without it, an interactive session with nobody in front of it waits at the question.
- Name the areas that require context beyond the code, and who has the most context on each one.
- Decide which of two patterns applies to new code.
- Buy a licence for a tool.
- Read the diff, and merge.

## Example

The repository and its numbers are invented.

```markdown
# Jardin 1.3.0: report for tablon

State now: not ready. 2 of the 17 required items that apply pass. Nothing is changed yet.

| # | Item | State | Found | Proposal |
|---|---|---|---|---|
| 1 | One setup command | missing | The README lists 6 manual steps. Step 4 fails: `createdb` finds no server | Add `npm run setup` |
| 2 | No variable set by hand | in part | `npm test` exits 1 without `SESSION_KEY` | Commit a local default, and list 5 names in `.env.example` |
| 3 | Local substitutes | in part | PostgreSQL has one. The mail service has none | A local mail catcher, started by the setup |
| 4 | Seed and test identity | in part | A seed exists, with no user | Two users, `member` and `editor` |
| 5 | The product starts | passes | `npm start`, then `GET /health` gives 200 | None |
| 6 | Checks | passes | `npm run lint` (3 s), `npm run types` (6 s) | None |
| 7 | Tests that can fail | in part | 41 tests pass. 1 of the 3 that I broke on purpose stayed green | Correct `login.test.ts` |
| 8 | Nothing shared between worktrees | missing | Both worktrees use the database `tablon_test` | A database name and a port per worktree |
| 9 | End-to-end tests | missing | None | Playwright, 2 journeys. Recommended, first |
| 10 | Unit tests of behaviour | in part | 3 of 20 tests in the sample prove nothing | Rewrite the 3 |
| 11 | Mutation testing | missing | None | By the agent. The run skill states the method |
| 12 | Tool that operates the product | missing | None | Playwright MCP in `.mcp.json` |
| 13 | Place for evidence | missing | None | `.evidence/`, ignored |
| 14 | Instruction file | in part | `CLAUDE.md` holds 310 lines, and there is no `AGENTS.md` | Move the text to `AGENTS.md`, under 200 lines. Question 2 concerns its text |
| 15 | Run skill | missing | None | `run-tablon` |
| 16 | One rule per topic | in part | 1 of 5 topics is written | See "Rules" |
| 17 | Layer documents | missing | Layers: `api`, `core`, `web` | Three documents |
| 18 | Design source | missing | No design. The product is the design | `docs/design/DESIGN.md` and 4 images |
| 19 | Areas beyond the code | missing | Candidates: deployment, payments | See question 1 |
| 20 | Map of the product | missing | None | 6 features, 14 terms, 3 paths |
| 21 | Skills where products read them | missing | None | `.agents/skills/`, with a copy in `.claude/skills/`. `npm run lint` also compares the two |
| 22 | Agent files | not applicable | The repository has none | None |
| 23 | Allow rules | missing | None | 6 commands, for Claude Code and Grok Build |
| 24 | Setup on a new worktree | missing | No setting exists for these products | The first lines of `AGENTS.md` |
| 25 | Further skills | missing | None | `how`, for questions on the code |
| 26 | A method | missing | None | Crisol, at its latest release |

## Rules

| Topic | Rule | Basis |
|---|---|---|
| SQL tables | Plural names, `bigint` identity keys, `timestamptz` | Observed: 11 of 12 tables. Recommended for migrations in use: separate deploys, because the last three releases ran next to the old one |
| HTTP API, paths and methods | Plural nouns in kebab-case, PATCH for a partial update | Observed: 18 of 18 routes |
| HTTP API, errors | `{ "error": { "code", "message" } }` | Observed: 17 of 18 routes. RFC 9457 is the usual advice. The pattern of the code stays, unless you decide otherwise |
| HTTP API, pages | An opaque cursor | Recommended: no route has pages, and the notices arrive while a user reads the list |
| Layers | `core` imports no adapter | Observed: 0 of 63 imports point outward |
| Comments | Doc comments only | Written in `CONTRIBUTING.md`. It stays |
| Titles | `type(scope): text` | Recommended: you merge by squash, so the title is the only text of a change in the log. The 200 last titles follow no pattern |

## Plan for the tests

One iteration, because unit tests exist and can fail. The missing kind comes first: end-to-end with Playwright, journeys "sign in" and "publish a notice", each with one refusal.

CI: the job `test` executes `npm test`, the same command as item 7. It ran 41 tests in its last execution. It does not execute the end-to-end tests, and I add no CI job.

## What changes

| Change | File |
|---|---|
| New | `scripts/setup.ts`, `scripts/mail-catcher.ts`, `.env.example`, `config/local.env` |
| New | `e2e/sign-in.spec.ts`, `e2e/publish.spec.ts`, `playwright.config.ts` |
| New | `AGENTS.md`, `api/AGENTS.md`, `core/AGENTS.md`, `web/AGENTS.md`, and a `CLAUDE.md` of one line next to each layer document |
| New | `docs/standards/sql-tables.md`, `http-api.md`, `layering.md`, `comments.md`, `titles.md` |
| New | `docs/design/DESIGN.md`, four images in `docs/design/screens/`, `docs/map.md`, `docs/preparation.md` |
| New | `.agents/skills/run-tablon/SKILL.md`, and its copy in `.claude/skills/run-tablon/` |
| New | `.mcp.json`, `.claude/settings.json`, `.grok/config.toml` |
| New, item 25 | The skill `how` in `.agents/skills/how/` with its licence, and its copy in `.claude/skills/how/`. `AGENTS.md` gives its path and the moment to read it |
| New, item 26 | The files of Crisol, at its latest release, in `.agents/skills/`, `.claude/skills/` and `.claude/agents/`, as its instructions list them |
| Edit, item 26 | `.gitignore` and `.git/info/exclude`: the rule `.crisol/` |
| New, item 26 | In `AGENTS.md`: every change goes through Crisol, from the smallest to the biggest, and an agent can start a run itself for work that it is given. You still approve each specification page |
| Edit | `package.json`: the scripts `setup`, `services:check`, `signin:check`, `e2e`. `lint` also runs `diff -r .agents/skills .claude/skills` |
| Edit | `src/config.ts`: the local defaults. `seed.ts`: two users. `test/db.ts`: a database per worktree. `test/login.test.ts` and `test/tags.test.ts`: three tests |
| Edit | `README.md`: the six manual steps become one command. `.gitignore`: `.evidence/`, and `.claude/worktrees/` because Claude Code makes its worktrees there |
| Move | The text of `CLAUDE.md` goes to `AGENTS.md`. `CLAUDE.md` keeps one line |
| Remove | Nothing |
| Tool | Playwright 1.x as a dependency of the repository, and its browser on your machine |

## What only you can do

- Trust the folder in Claude Code and in Grok Build. Without trust, Grok Build reads neither `AGENTS.md` nor the skills of the repository.
- After the merge, start `claude` in the main checkout one time, and approve the server `playwright` of `.mcp.json`. Do it again in each separate clone. Without it, an interactive session with nobody in front of it waits at that question.

## Questions

1. Who has the most context on deployment and on payments? `AGENTS.md` names them as the people to ask. Proposed: you, for both.
2. Do you want this rule in `AGENTS.md`: "A change updates the documents that it makes false"? The documents are `AGENTS.md`, the run skill, the layer documents, the standards and the map of the product. Proposed: yes. It keeps these files true between two checks.
3. Do you accept each proposal? Answer "yes", or name the items that you adjust or decline.
```
