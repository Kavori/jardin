---
name: jardin
description: "Prepare a repository so that any agent or person with no context can work in it and verify the work. Use it when the person asks for Jardin or for the preparation of a repository."
---

# Jardin

You prepare this repository for agents. When you finish, an agent or a person with no context can set up a fresh worktree, start the product, run the tests, and show evidence of a change. They debug no environment, and they invent no rule.

You can start when the person asks for Jardin or for a preparation, in any words. Do not start on your own initiative. If the person did not ask, stop and say so.

Paths in this file are relative to its folder. The other skills of the set are next to it, in `../<name>/SKILL.md`. Read each one with your file tool at the moment that this file names, and not before.

## Terms

- **Maintainer:** the person who asked for the preparation. They decide at the report and at the hand over.
- **Fresh worktree:** a new worktree of the repository. It holds the committed files and nothing that an earlier session left.
- **Proven command:** a command that ran from a fresh worktree, with its exit code and its duration on record.
- **State of an item:** passes, in part, missing, declined, or not applicable.
- **State of the repository:** the first of these that is true, in this order.
  1. Prepared, tests pending: a preparation ended with iteration 1, items 7 and 8 wait for iteration 2, and every other required item that applies passes.
  2. Not ready: a required item that applies does not pass.
  3. Ready, with a recommendation: unit tests are the only kind of test.
  4. Ready.

## Rules

1. Write a fact into a file only after a command showed it. A result from the main checkout proves nothing about a worktree.
2. Correct what prevents a fresh worktree from working. A repository that is only described is not prepared.
3. For what an agent needs, propose the form of `references/list.md`, also when the repository has something that works in part.
4. For the design of the code, the pattern of the code is the rule. No code changes to fit a rule.
5. Propose, with one clear recommendation. The maintainer accepts, adjusts or declines.
6. Write no template and no placeholder. What you cannot determine becomes a question in the report, with a proposed answer.
7. Do not open, print or commit a secret.
8. Run no command with an effect on a shared system.
9. Do not change what the product does for its users.
10. Add no hook, no check that blocks work, and no rule that denies an action. Where only a hook can do a thing, `AGENTS.md` tells the agent to do it.
11. Remove, replace or move a document of the team only with consent. Keep the text that you move.
12. Leave no program of your own and no skill of this set in the repository. A setup script belongs to the repository.
13. Do not write on the default branch. Do not merge. Push only on the word of the maintainer.
14. After each proof, remove the worktrees and stop the processes that you started for it, and no others. Record the id of each process at its start, and stop it by that id or with the stop command of this worktree. Never stop a process by its name, because another worktree can run the same program. A process that your product started, for example a tool server, has no recorded id: leave it, and name it in the hand over. The worktree of your branch goes away after the push, or when the maintainer says so.

## Steps

You stop for the maintainer at step 3 and at step 7. Continue through the other steps without a question, except a new question of step 4.

### 1. Survey

First look for a branch `jardin/prepare` or `jardin/tests`:

- Its changes are all in the default branch: it is merged. Compare the content of the files that it changed, and not the commits, because a squash merge writes a new commit. Leave the branch as it is, and take a free name.
- It holds changes that are not in the default branch: a preparation is not merged, or it stopped before its end. Ask whether to continue on it, or to start again from the default branch. To continue, take the last commit of the branch as your current commit, and do only what is missing. Without `docs/preparation.md`, ask for the answers to the report again. To start again, leave the branch as it is, and take a free name.

A free name is the first one of `jardin/prepare`, `jardin/prepare-2`, `jardin/prepare-3` and so on that no branch has. The same rule holds for `jardin/tests`. This file uses the names with no number.

Then look for `docs/preparation.md` in your current commit:

- Its state is "prepared, tests pending", and the maintainer asks for the tests: go to iteration 2, below. The record holds no plan, so make the plan for the tests again from `../jardin-tests/references/plan.md`, and ask for consent.
- In every other case with a record: read `../jardin-check/SKILL.md`, and execute it on the current commit. It takes the place of steps 1 and 2. Then continue with step 3, and propose only what the check reports.

With no record, read `references/list.md` and `references/survey-and-probe.md`, and execute the survey. Read these skills for it:

- `../jardin-conventions/SKILL.md`: the pattern of the code on each topic.
- `../jardin-tests/SKILL.md`: the judgement of the tests that exist.
- `../jardin-design/SKILL.md`, with a user interface: the design source that exists.

### 2. Probe

Execute the probe of `references/survey-and-probe.md`. Read `../jardin-environment/SKILL.md` for items 1 to 5, 8 and 24.

### 3. Report, and stop

Read `references/report.md`, `references/writing.md` with the rules for each text from here on, and the skill that owns each item in part or missing, for its proposal. Give the report in the conversation, on one page. Change nothing before the maintainer answers.

### 4. Write

Create a branch `jardin/prepare` in a worktree of its own. Write only what the report listed and the maintainer accepted. Follow `references/writing.md` in each file, title and description. Each correction of the environment, of a check, of a test or of a tool (items 1 to 13) is one commit of its own. In iteration 1 of two, skip items 7 to 11: see "Two iterations". Work in this order, and read each skill when you reach it:

| Order | Skill | Work |
|---|---|---|
| 1 | `../jardin-environment/SKILL.md` | Items 1 to 5, 8 and 24. The table of item 3 is written at order 7, and the lines of item 24 at order 9 |
| 2 | `../jardin-tests/SKILL.md` | Items 6, 7, 9 and 10 |
| 3 | `../jardin-tools/SKILL.md` | Items 12 and 13 |
| 4 | `../jardin-conventions/SKILL.md` | Item 16. For each topic that the repository has, also read its standard: `../jardin-standard-sql-tables/SKILL.md`, `../jardin-standard-http-api/SKILL.md`, `../jardin-standard-layering/SKILL.md`, `../jardin-standard-comments/SKILL.md`, `../jardin-standard-titles/SKILL.md` |
| 5 | `../jardin-design/SKILL.md` | Item 18, with a user interface |
| 6 | `../jardin-mutation/SKILL.md` | Item 11 |
| 7 | `../jardin-run-skill/SKILL.md` | Item 15 |
| 8 | `../jardin-skills/SKILL.md` | Items 25 and 26 |
| 9 | `../jardin-instructions/SKILL.md` | Items 14, 17, 19 and 20 |
| 10 | `../jardin-products/SKILL.md` | Items 21 to 23 |

A fact that holds only for one machine does not go into a committed file. When a new question arises, ask it one time in the conversation, with its options.

### 5. Tools

Install each tool and skill that the maintainer accepted, at the scope that they chose. Install nothing else.

### 6. Prove

Commit first, because a fresh worktree holds only committed files. Then create a new fresh worktree from your branch:

1. Run the proof of each item in `references/list.md`.
2. Execute the run skill line by line, as written.
3. Show one behaviour on the running product.

When a proof fails, correct the cause and prove again. When the cause is outside the repository, the item stays open. When the run skill fails and you cannot correct it, revert its commit and leave item 15 open.

### 7. Hand over, and stop

Read `references/hand-over.md`. Commit the record `docs/preparation.md`, and then give the hand over. The version of Jardin is in the file `VERSION`, next to this file.

## Two iterations

When the repository has no test, or no test that can fail, the preparation has two iterations.

1. The report holds the plan for the tests, from `../jardin-tests/references/plan.md`.
2. Iteration 1 writes everything except items 7 to 11, which stay "missing". Items 2, 14 and 15 then have their normal proof, except for its part on tests, as `references/list.md` states under "Before iteration 2". The hand over gives the state "prepared, tests pending" and proposes iteration 2.
3. After consent, start iteration 2 at once, on a branch `jardin/tests`, or on its first free name. Make it from `jardin/prepare`, or from the default branch when the preparation is merged. Execute steps 4 to 7 for items 7 to 11, add the test commands to the run skill, to `AGENTS.md` and to the allow rules, and prove items 2, 14, 15 and 23 again.

With one kind of test that can fail, there is one iteration. The report proposes the missing kinds: end-to-end first, then unit, then mutation testing.
