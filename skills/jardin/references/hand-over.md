# The hand over and the record

## The order

1. Every proof ran from a fresh worktree of your last commit.
2. Write the record `docs/preparation.md`, and commit it.
3. Give the hand over in the conversation, and stop.
4. On the word of the maintainer, push the branch and open one merge request. The hand over is its description. Do not merge.
5. Remove the worktree of the branch. Without a push, ask first, and keep the branch.

The worktrees and the processes of the proofs are already gone before order 2.

## The form of the hand over

1. The state of the repository, the number of required items that pass, the commit that you proved, the branch, and whether it is pushed.
2. One line per item, with all 26 numbers: the state, the proof, the exit code and the duration.
   - Item 11 by hand: the list of the mutations with the result of each one.
   - Item 10: your judgement. Item 19: the confirmation of the maintainer.
   - Every other item has a command and its exit code.
   - A proof that breaks code: say what you broke. A failing test is then the expected result.
3. What stays open: each item that does not pass, each failing command with its cause, and each thing that only a person can do.
4. The decision that you ask for. With "prepared, tests pending", it includes the proposal to start iteration 2.

The first line gives the state of the repository, by the order of the terms in `../SKILL.md`. A required item that stays open means "not ready", with one exception: items 7 and 8 that wait for iteration 2.

## The form of the record

`docs/preparation.md` holds the version of Jardin, the date, the state of the repository, one line per item with its state and its command, and each declined form. The check runs these commands, so a path or a name is not sufficient where a command exists. Only items 10, 11 by hand and 19 have a basis and no command.

- It holds no duration and no exit code, because they are facts of one machine.
- An item with a declined form has the state "declined", and its line says whether the proof passes.
- With two iterations, iteration 2 replaces the record.

## Example of a hand over

The repository and its numbers are invented.

```markdown
# Jardin 1.3.0: hand over for tablon

State: ready. 17 of 17 required items that apply pass from a fresh worktree at `4be1c02`. Branch `jardin/prepare`, 14 commits, not pushed.

| # | Item | State | Proof | Exit | Time |
|---|---|---|---|---|---|
| 1 | One setup command | passes | `npm run setup`, two times | 0, 0 | 48 s, 4 s |
| 2 | No variable set by hand | passes | `env -i` with `PATH` and `HOME`: `npm run lint`, `npm test` | 0, 0 | 3 s, 21 s |
| 3 | Local substitutes | passes | `npm run services:check` | 0 | 1 s |
| 4 | Seed and test identity | passes | `npm run signin:check`: `member` 200, `editor` 200 | 0 | 1 s |
| 5 | The product starts | passes | `npm start`, `GET /health`, one notice published | 0 | 5 s |
| 6 | Checks | passes | `npm run lint`, `npm run types` | 0, 0 | 3 s, 6 s |
| 7 | Tests that can fail | passes | `npm test`: 42 tests. `core/publish.ts` broken: 2 fail. Restored: 42 pass | 0, 1, 0 | 21 s |
| 8 | Nothing shared between worktrees | passes | `npm test` in two worktrees at the same time | 0, 0 | 24 s |
| 9 | End-to-end tests | passes | `npm run e2e`: 2 journeys. Sign-in broken: 1 fails | 0, 1 | 19 s |
| 10 | Unit tests of behaviour | passes | Judgement: the 3 tests are rewritten, and each fails on a broken behaviour | | |
| 11 | Mutation testing | passes | See "Mutations" | | |
| 12 | Tool that operates the product | passes | `npx playwright --version`. The tool `browser_take_screenshot` wrote `.evidence/board.png` | 0 | 6 s |
| 13 | Place for evidence | passes | `git check-ignore .evidence/x`. `git ls-files .evidence` prints nothing | 0, 0 | 1 s |
| 14 | Instruction file | passes | `wc -l AGENTS.md`: 142. `ls` of its 23 paths. Its 9 commands ran in items 1, 5, 6, 7 and 9 | 0, 0 | 1 s |
| 15 | Run skill | passes | `run-tablon`, 96 lines, executed line by line | 0 | 95 s |
| 16 | One rule per topic | passes | `cd docs/standards && ls sql-tables.md http-api.md layering.md comments.md titles.md`: 5 files for 5 topics | 0 | 1 s |
| 17 | Layer documents | passes | `wc -l api/AGENTS.md core/AGENTS.md web/AGENTS.md`: 31, 44, 38. `ls` of their 17 paths | 0, 0 | 1 s |
| 18 | Design source | passes | `grep DESIGN.md AGENTS.md`. `ls` of its 11 paths, 4 images for 4 screens | 0, 0 | 1 s |
| 19 | Areas beyond the code | passes | Confirmed by Ana | | |
| 20 | Map of the product | passes | `ls` of its 20 paths | 0 | 1 s |
| 21 | Skills where products read them | passes | `diff -r` prints nothing. Claude Code lists `run-tablon` | 0 | 1 s |
| 22 | Agent files | not applicable | | | |
| 23 | Allow rules | passes | `jq .permissions .claude/settings.json` and `cat .grok/config.toml`: the 6 commands, and no other rule | 0, 0 | 1 s |
| 24 | Setup on a new worktree | passes | `head -5 AGENTS.md` shows the command of item 1 | 0 | 1 s |
| 25 | Further skills | declined | Ana declined `how` | | |
| 26 | A method | declined | Ana declined Crisol | | |

## Mutations

In `core/publish.ts`, by hand, each one reverted after the run of `npm test`:

| # | Change | Result |
|---|---|---|
| 1 | Line 14: `>` becomes `>=` | Caught: "a title of 80 characters is accepted" |
| 2 | Line 18: the check of the role is removed | Caught: "a member does not publish" |
| 3 | Line 22: `trim()` is removed | Survived. New test: "a title of spaces is refused". It catches the mutation |
| 4 | Line 27: the return value becomes `null` | Caught: "the new notice has an id" |
| 5 | Line 31: the date is not set | Caught: "a new notice comes first" |

The new test makes 42 tests from 41.

## Open

- Nothing in the repository.
- For you: after the merge, start `claude` in the main checkout one time, and approve the server `playwright` of `.mcp.json`. Do it again in each separate clone.
- CI does not execute `npm run e2e`. Jardin adds no CI job.

## Your decision

Read the diff with `git diff main...jardin/prepare`. When you say so, I push the branch and open one merge request with this text. I do not merge.
```

## Example of a record

```markdown
# Preparation

Jardin 1.3.0, 2026-12-30. State: ready.

| # | State | Command or basis |
|---|---|---|
| 1 | passes | `npm run setup` |
| 2 | passes | `npm run lint`, `npm test`, with an empty environment |
| 3 | passes | `npm run services:check` |
| 4 | passes | `npm run signin:check` |
| 5 | passes | `npm start`, `GET /health` |
| 6 | passes | `npm run lint`, `npm run types` |
| 7 | passes | `npm test` |
| 8 | passes | `npm test`, in two worktrees |
| 9 | passes | `npm run e2e` |
| 10 | passes | Judgement of the agent |
| 11 | passes | By the agent. The method is in `run-tablon` |
| 12 | passes | `npx playwright --version`, then one screenshot with `browser_take_screenshot` |
| 13 | passes | `git check-ignore .evidence/x`, `git ls-files .evidence` |
| 14 | passes | `wc -l AGENTS.md`, `ls` of its paths, its commands |
| 15 | passes | `wc -l .agents/skills/run-tablon/SKILL.md`, then each of its commands |
| 16 | passes | `cd docs/standards && ls sql-tables.md http-api.md layering.md comments.md titles.md` |
| 17 | passes | `wc -l api/AGENTS.md core/AGENTS.md web/AGENTS.md`, `ls` of their paths |
| 18 | passes | `grep DESIGN.md AGENTS.md`, `ls` of its paths |
| 19 | passes | Confirmed by the maintainer |
| 20 | passes | `ls` of the paths in `docs/map.md` |
| 21 | passes | `diff -r .agents/skills .claude/skills` |
| 22 | not applicable | No agent files |
| 23 | passes | `jq .permissions .claude/settings.json`, `cat .grok/config.toml` |
| 24 | passes | `head -5 AGENTS.md` |
| 25 | declined | |
| 26 | declined | |

## Declined

- 25: the skill `how`.
- 26: Crisol.
```

## Examples of the other states

The first line of the hand over, for each state of the repository:

```markdown
State: ready. 17 of 17 required items that apply pass from a fresh worktree at `4be1c02`.

State: ready, with a recommendation. 17 of 17 required items that apply pass. Unit tests are the only kind of test. I recommend two end-to-end journeys: "sign in" and "publish a notice".

State: prepared, tests pending. 15 of 17 required items that apply pass. Items 7 and 8 wait for iteration 2. Do you want me to start it now?
```

The line of an item that waits for iteration 2. The state is "missing", and the proposal names the iteration:

```markdown
| 7 | Tests that can fail | missing | No test exists | Iteration 2: Playwright, the journey "publish a notice" |
```

An item whose form the maintainer declined, and whose proof passes. The state is "declined", and the proof says that it passes:

```markdown
| 18 | Design source | declined | The team keeps it in `docs/ui/`. The proof passes: `grep docs/ui AGENTS.md`, `ls` of its 9 paths | 0, 0 | 1 s |
```

The same item in the record, and its line under "Declined":

```markdown
| 18 | declined | The proof passes: `grep docs/ui AGENTS.md`, `ls` of the paths in `docs/ui/README.md` |

- 18: the folder `docs/design/`. The team keeps `docs/ui/`.
```

A declined required item whose proof passes counts as passed. A declined required item whose proof fails leaves the repository "not ready".
