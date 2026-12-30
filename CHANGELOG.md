# Changelog

## 1.1.0

No test session ran with these changes. They rest on the documentation of each product, read on 2026-12-30, and on the check of the set.

- **Instruction files and copies.** The form stays: `AGENTS.md` holds the text, `CLAUDE.md` imports it with one line, and Claude Code gets a real copy of each skill. `jardin-products` now gives the reasons. Claude Code can read `AGENTS.md` by itself, but a personal `CLAUDE.local.md` stops that. A clone on Windows gets a text file in place of a link. `jardin-check` now also finds links, and says which side of a different copy is newer.
- **Edited skills.** The line for `AGENTS.md` now says to edit only `.agents/skills/<name>/`, gives one command that renews the copy in the same commit, and asks for `diff -r` before the commit. Jardin recommends the same comparison in the check command of the repository.
- **Writing guide.** `jardin` has a guide for each text that a preparation writes. Two of its parts are adapted from pstack.
- **Worktrees.** `jardin-products` names the place where each agent product makes its worktrees. `.gitignore` gets a line only for a place in the repository.
- **`.mcp.json`.** `jardin-tools` warns that Claude Code asks a person to approve a new server, and that an interactive session with nobody in front of it waits there. The approval comes after the merge. Jardin approves no server.
- **Titles.** `type(scope): text` is the recommendation. A log of fewer than 20 titles does not replace it.
- **Seeds and test keys.** A seed refuses to run against production. A local setup with public test keys stays off public chains.
- **Start.** An agent can start Jardin when the person asks for it.
- **Tool configuration.** The desktop app of Grok Build reads `.cursor/mcp.json`.
- **Check of the set.** `tests/check_set.py` compares each place that names the version.

## 1.0.0

The first public version.

- 17 skills that prepare a repository for agents and check it against a list of 26 items.
- `interrogate`, a skill that Jardin writes into a repository where a wrong change is costly.
- Tested on Linux, in throwaway repositories, with Claude Code and the terminal program of Grok Build. [The test report](docs/test-report.md) has the results and the limits.
