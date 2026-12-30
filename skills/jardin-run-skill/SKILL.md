---
name: jardin-run-skill
description: "Write the run skill of a repository: how an agent sets up, starts, checks, tests and operates the product and shows evidence. Use it when that skill is absent, or to prove an existing one again after the product changed."
---

# The run skill

You own item 15 of the Jardin list. You write one skill in the repository, `run-<name>`. An agent that never saw the product reads it in the middle of a task, and then runs the product and shows evidence.

Paths in this file are relative to its folder. When a person called you alone, read `../jardin/references/alone.md` first: state what you will write, and wait for a yes.

## Before you write

1. Ask the repository first, and the person last: the task runner, the CI files, the scripts, the tests, the routes. Ask the person only what no file and no command shows.
2. In a repository with several products, write one run skill for each product that the maintainer chose. When nobody chose, ask which ones.
3. The setup, the start and the tests work in a fresh worktree. When they do not, `../jardin-environment/SKILL.md` or `../jardin-tests/SKILL.md` comes first. When you work alone and the correction is large, report what fails, and stop.

## The file

`.agents/skills/run-<name>/SKILL.md`. The name of the product is short and in lower case. Do not name the skill `verify`: an agent product can start a skill of that name by itself.

`references/example.md` is a completed one. Read it before you write.

- The front matter holds `name`, equal to the folder, and a `description` that names the product and says when to use the skill.
- It has fewer than 150 lines.
- It has these parts, in this order:

| Part | Content |
|---|---|
| Setup | The one command, what must be installed before it, and the table of the local services: service, substitute, start command, health check |
| Start | The command, how to find the address, the health check, and the stop. For a library or a command-line tool: the build, and one call of the built artifact |
| Check | Lint and type checking, for everything and for one file |
| Test | The suite, one test, the end-to-end tests, each with its usual duration. Before iteration 2 of a preparation, this part says "No tests yet" in place of commands, or, where tests exist, "The tests cannot fail yet: do not rely on them". The method of mutation testing, from `../jardin-mutation/SKILL.md` |
| Operate | The tool, how to reach the product, the test users with their local password, and one worked example of a real user path with its expected result |
| Evidence | What to capture, and the folder. Capture the action and the result. Check an effect that the screen does not show, for example a row or a message |
| Cleanup | How to stop what this worktree started, and what to remove. The evidence stays |
| Known pitfalls | What failed in your own run and is not corrected, each with its solution. A tool that could not be installed, with the reason and with what to do instead. No invented ones |

Rules for the text, with those of `../jardin/references/writing.md`:

1. Each command is complete. A reader copies it, and nothing has to be replaced, except a name of a file or a test.
2. Write only what changes what the reader does. Do not explain the code.
3. Point to a file that exists, and do not repeat it.
4. Stop a process by the id that the start recorded, and never by its name. Record the id of the server itself: a stop of a task runner, such as `npm start`, can leave the server running. Check after the stop that the port is free.
5. Write no secret. The password of a local test user is not one.
6. Name what a reader must not run, for example a deployment script, when such a thing exists.
7. A long part, for example the map of the features, goes into a file next to the skill.
8. The skill names no skill of Jardin, because the repository must work without it.

## Prove it

A run skill that nobody executed is a draft.

1. Commit it. Create a new fresh worktree from that commit.
2. Execute the skill from its first line to its last, as written. Do not use what you know from the writing. When a line needs a step that it does not name, the line is wrong.
3. Operate the product along the worked example, and open the evidence to see that it shows the result.
4. Execute the cleanup. Then check that nothing of yours still runs, and that the evidence is still there.
5. After a correction, start again from a new worktree.

When you cannot correct a failure, revert the commit of the skill, and report item 15 as open, with the line that failed and its output.

## Prove an existing one again

1. Execute it as above, in a fresh worktree of the current commit.
2. For each line that fails, decide where the fault is. When the product changed on purpose, correct the skill. When the product is broken, report the fault, and leave the line.
3. Add what is missing from the table of parts. Remove what is false. Keep the text of the team where it is true.
4. When the skill has another name or place, propose the move, and do it only with consent.

## Keep its copies equal

A product that does not read `.agents/skills/` gets a copy of the skill. After each change of the skill:

1. Edit only `.agents/skills/run-<name>/`, and never a copy.
2. Renew each copy in the same commit. For Claude Code: `rm -rf .claude/skills/run-<name> && cp -R .agents/skills/run-<name> .claude/skills/run-<name>`. For a copy in `.kiro/skills/`, which only an older Kiro needs, do the same there.
3. Before you commit, compare: `diff -r .agents/skills/run-<name> .claude/skills/run-<name>` must print nothing.

`../jardin-products/SKILL.md`, item 21, says which products need a copy. It also has the line for `AGENTS.md`, and the comparison for the check command of the repository.

## Report

Give the number of lines, the durations of the setup and the suite, the path of the evidence, what you corrected, and what is still open.

The parts of the file, and the rule that a skill nobody executed is a draft, are from the skills `create-verification-skill` and `maintain-verification-skill`, and from the playbook `authoring-a-skill` of the skill `poteto-mode`, adapted from pstack 0.15.51, MIT licence. Its text is in `references/LICENSE-pstack`.
