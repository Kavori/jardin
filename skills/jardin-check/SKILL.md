---
name: jardin-check
description: "Check whether a repository is still ready for agents: one line per item of the Jardin list and one line per finding. It changes no file. Use it to audit a prepared repository, or before a second preparation."
---

# Check a repository

You answer one question: is this repository still ready? You run the proofs, you give a report, and you change no file of the checkout of the user. You make no commit.

Paths in this file are relative to its folder.

## Read first

1. `../jardin/references/list.md`: the 26 items, each with its form, its level and its proof.
2. `../jardin/references/survey-and-probe.md`: the rules of the survey and of the probe. You follow all of them.
3. `docs/preparation.md` in the repository: the record of the last preparation. It holds the version of Jardin, the state of each item with its command, and the declined forms. When the file is absent, say so, and check the repository against the list alone.
4. `../jardin/VERSION`: the version of Jardin that is installed. When it differs from the record, say so in the report.

## Survey and probe

Execute the survey, and then the probe, as that file says. For the check, add these rules:

- Take the command of each item from the record. When the record has none, take it from the run skill or from `AGENTS.md`.
- Compare the copies of each skill with `diff -r`. A skill with no copy, for a product that needs one, is also a finding. Current Kiro needs none: its CLI from 3.7.1 and its IDE, tested with 1.7.76, read `.agents/skills/`. Compare `.kiro/skills/` when it exists, because the CLI loads that copy in place of the real folder. When a copy differs, say which side has the later commit, from `git log -1 --format=%cI -- <folder>`, so that nobody replaces the newer text.
- Look for links with `git ls-files -s | grep '^120000'`, because `diff -r` follows them. A link in place of a copy of a skill or of a `CLAUDE.md` is a form that Jardin does not recommend.
- With Claude Code in use, each `AGENTS.md` has a `CLAUDE.md` with the one line `@AGENTS.md` next to it.
- For an agent file in another format, compare the text and the tool limits. With `kiro-cli` installed, run `kiro-cli agent validate --path <file>` for each `.json` file in `.kiro/agents/`.
- For items 10, 19 and 20, use the proof that the list names. When only a person can confirm an item, write "confirmed on <date of the record>".
- When the record counts `Source:` lines for item 16, check in its place that each topic has its file. Earlier versions of Jardin wrote such a line, and this version writes none.
- Two forms of earlier versions are findings, and the item still passes: a `Source:` line in a file of `docs/standards/`, and a list of item 19 that says what an agent must not do without the person. The list now names whom to ask, and it blocks no change.

## Report

Give the report in the conversation. Do not write it to a file.

1. The state of the repository, in one line. The first of these that is true: prepared, tests pending (the record says so, and items 7 and 8 are the only required items that do not pass. Items 2, 14 and 15 pass their normal proof, except for its part on tests, as the list states under "Before iteration 2"); not ready (a required item does not pass); ready, with a recommendation (unit tests are the only kind of test); ready.
2. One line per item of the list: the number, the name, the state, and the command with its exit code and duration. A state is: passes, in part, missing, declined, or not applicable.
3. One line per finding. A finding is one of five things:
   - a path that does not exist, with the file and the line that names it;
   - a failing command, with the file that names it and the last line of its output;
   - a file over its limit, with its length;
   - a topic with no written rule;
   - a form that Jardin does not recommend, with the form of the list.
4. When you find none, write "No finding".

Rules for the report:

- An item that a maintainer declined keeps the state "declined". Run its proof and say whether it passes. Do not propose the declined form again. When its proof passes, it counts as passed.
- A required item with a failing proof is never "passes", also when its file exists.
- Propose no change to the design of the code.

With Crisol in the repository (`.agents/skills/crisol/` exists), also list the open lessons and debts. They are the lines that start with `- lesson:` or `- debt:` in `docs/changes/`. Give the age of each one, from the date in the name of its file.

## End

Clean up as `../jardin/references/survey-and-probe.md` says, also the databases that your probe made. Then run `git status --short` and `git worktree list` in the checkout of the user, and confirm that both show what they showed before you started.

When the report has findings, say that a new preparation with `jardin` corrects them. Start it only when the person asks for it.
