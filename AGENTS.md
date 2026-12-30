# Jardin

This repository holds a set of 17 skills that prepares a repository for agents. The specification is `docs/manifesto/jardin-1.2.0.md`.

## This repository is public

Everything here is public: files, commit messages, branch names and pull requests. Do not write the name of a client, a company or a person, a private host name or address, a path of a personal machine, or a working note for the owner. Use invented names, for example Acme. When you are not sure, ask before you push.

## Layout

- `skills/`: the set. Only this folder is installed. `skills/jardin/SKILL.md` is the entry, and `skills/jardin/references/list.md` holds the 26 items.
- `skills/jardin/VERSION`: the version number. The name and the title of the specification, `README.md`, `INSTALL.md`, `CHANGELOG.md` and the examples of the report, the hand over and the observed rule repeat it, and the check compares them.
- `docs/test-report.md`: what was tested, and what was not.
- `tests/check_set.py`: the check of the set. `tests/sessions/`: the driver of the test sessions, the sources of the throwaway repositories and their answer keys. `tests/README.md` explains both. Nothing under `tests/` is installed.

## Rules for a change

1. A skill is text. Add no program under `skills/`.
2. `skills/jardin/SKILL.md` has fewer than 150 lines, and each other `SKILL.md` has fewer than 200. A table that only one moment requires goes into `references/`.
3. A skill names another file by its path relative to its own folder. The 17 folders are always side by side.
4. A description has fewer than 250 characters and says when to use the skill. Every session of a user loads all of them.
5. Each recommended form names its source: a document with the date on which it was read, a measurement, or the word "Judgement".
6. A copy from pstack keeps its text. An adapted text says that it is adapted, and from which skills. A skill with either one holds `references/LICENSE-pstack`.
7. No skill depends on Crisol. A default standard names no command and no file of Crisol.
8. Write in plain English, with short sentences and no em dashes.
9. `skills/jardin/LICENSE` and `skills/jardin-skills/references/LICENSE` equal `LICENSE` at the root. They carry the notice into an installed set and into a copied `interrogate`.

## Check

Run `python3 tests/check_set.py --complete` before a commit, and `python3 tests/test_driver.py` after a change of the driver. Both need Python 3.9 or later. The second one also needs Git, and macOS or Linux.
