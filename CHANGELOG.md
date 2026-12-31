# Changelog

## 1.3.0

This version changes texts of the set. No new preparation session ran for 1.3.0, and no other session tested these changes. They rest on judgement and on the check of the set.

- **Areas and who to ask.** Item 19 names the person who has the most context on each area, so that an agent or the person who runs a change can ask them. The list blocks no change. The column "Without them, do not" is gone from the example. The separate part "Do not modify" stays.
- **Crisol in `AGENTS.md`.** With Crisol installed, `AGENTS.md` says that every change goes through Crisol, from the smallest to the biggest, and that an agent can start a run itself for work that it is given. The owner still approves the specification page. The skill of Crisol 1.2.0, and of each earlier version, has another rule for the start of a run, so `jardin-skills` asks for a later version.
- **Sources.** A file that Jardin writes into a repository no longer names the source of a rule. The report gives it: the counts in the code, or the recommendation with its reason. The list and the reference pages of Jardin keep their sources.
- **Repositories that an earlier version prepared.** `jardin-check` reports a `Source:` line in `docs/standards/`, and a list of areas that blocks a change, as findings. Items 16 and 19 still pass. With Crisol installed, items 14 and 26 are open until `AGENTS.md` holds the new sentence.
- **Checklist of Crisol.** The specification now names the one difference from the repository checklist of Crisol 1.0.0. That checklist asks for the person who is responsible for an area.

## 1.2.0

Support for the current Kiro. Sessions with Kiro CLI 3.14.0 and Kiro IDE 1.7.76 ran the texts of 1.1.0 on macOS, and these changes follow from them and from the documentation of Kiro, read on 2026-12-30. The texts of 1.2.0 then had one check, in Kiro CLI 3.14.0 from `~/.agents/skills/`: all 17 skills loaded, and `jardin-products` asked for no copy in `.kiro/skills/`. No complete preparation ran with them. [The test report](docs/test-report.md) has the results and the limits.

- **Skills of a repository.** Kiro CLI from 3.7.1 and the current Kiro IDE read `.agents/skills/`, so Jardin makes no copy in `.kiro/skills/` for them. Only an older Kiro gets that copy.
- **Repositories with both folders.** They keep working. `jardin-check` still compares `.kiro/skills/` when it exists, because Kiro CLI loads that copy in place of the real folder. `jardin-products` proposes to remove a copy that nobody needs, and removes it only with consent.
- **Installation.** The folder for the current Kiro is `~/.agents/skills/`. `~/.kiro/skills/` is for an older version. When you change the folder, do step 1 of `INSTALL.md` first, because an old copy in `~/.kiro/skills/` hides the new one.
- **Agent files.** `jardin-products` and `jardin-check` run `kiro-cli agent validate --path <file>` for each `.json` file. The texts now say that a review agent with a shell can still write a file, and that only its rule holds it back.
- **Tool configuration.** Kiro denies its own agent each write to `.kiro/settings/`. When Kiro executes Jardin, the maintainer gets the text of `.kiro/settings/mcp.json` and adds the file.

## 1.1.0

At its release, no test session had run with these changes. They rest on the documentation of each product, read on 2026-12-30, and on the check of the set.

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
