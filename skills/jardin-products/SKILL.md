---
name: jardin-products
description: "Put the skills, agent files and allow rules of a repository where Claude Code, Grok Build, Antigravity and Kiro read them. Use it when a product does not see a skill or an agent file, or when a team adds a product."
---

# Places per agent product

You own items 21, 22 and 23 of the Jardin list. One real place holds each thing. A product that does not read that place gets the smallest copy or pointer.

Paths in this file are relative to its folder. Read `references/places.md` first. It holds the table of places per product and per surface, and it says which cells were tested.

When a person called you alone, read `../jardin/references/alone.md` first: state what you will write, and wait for a yes. It also says what to do when `AGENTS.md` does not exist.

## Which products

Write only for the products in use. A folder such as `.claude/`, `.grok/`, `.cursor/`, `.agents/` or `.kiro/` is a sign of use. When the signs are not clear, ask. A product that is not in use gets no file.

Grok Build has two surfaces, a terminal program and a desktop app, and they read different files. Ask which one the team uses.

## Item 21: skills

1. The real folder of each skill of the repository is `.agents/skills/<name>/`. The name of the folder is the `name` in its front matter.
2. Claude Code in use: copy the whole folder to `.claude/skills/<name>/`, and commit the copy. A copy is a real folder, and not a link: a clone on Windows gets a text file in place of a link. `references/places.md` has the reasons under "Why an import and copies".
3. Kiro in use: its CLI from 3.7.1 and its current IDE read `.agents/skills/`, so make no copy. Copy the whole folder to `.kiro/skills/<name>/` only when the team uses an older version. `kiro-cli --version` gives the version of the CLI. When a copy exists and nobody uses an older version, propose its removal in the report, and remove it only with consent. A copy that stays must be equal: the CLI loads it in place of the real folder.
4. When a skill has its real folder in `.claude/skills/` or `.kiro/skills/`, move it to `.agents/skills/` with `git mv`, and make the copy that a product in use needs. When a link stands in place of a copy, replace it with the copy. Do this only with consent.
5. Do not link the folder `.claude` itself. Claude Code creates no worktree when `.claude` is a link.
6. Add this line to `AGENTS.md`, with the folders that exist: "Edit a skill only in `.agents/skills/<name>/`, and never in its copy. Renew the copy in the same commit: `rm -rf .claude/skills/<name> && cp -R .agents/skills/<name> .claude/skills/<name>`. Before you commit, `diff -r .agents/skills/<name> .claude/skills/<name>` must print nothing." With a copy in `.kiro/skills/`, the line gives both commands for that folder too.
7. When a copy differs from its real folder, read both before you replace one. Somebody can have edited the copy. Bring that edit into the real folder first.
8. When the repository has one command for its checks, for example the lint command or a target `check`, recommend in the report that it also compares the folders: `diff -r .agents/skills .claude/skills`, and the same for `.kiro/skills` when it exists. A stale copy, or a skill with no copy, then fails the check. Windows has no `diff -r` outside Git Bash, so a team that works there needs the comparison as a script of its own. Add it only when the maintainer accepts it.

Never put one of the 17 skills of Jardin into the repository. `interrogate` is not one of them: it is a file that Jardin writes for the repository.

**Proof:** `diff -r .agents/skills/<name> .claude/skills/<name>` prints nothing for each skill and each copy. `git ls-files -s | grep '^120000'` names no skill folder and no `CLAUDE.md`: that mode is a link, and `diff -r` does not see it. The product that executes you lists the skill. When a new session is necessary to see it, start one or say that the maintainer must.

## Item 22: agent files

This item applies only when the repository has an agent file. Do not write a new agent.

1. The source is `.claude/agents/<name>.md`. When the only file is in the format of another product, make the source from it.
2. For each other product in use, read `references/agent-files.md` and write its file from the source.
3. An agent that must not edit has no edit tool in each format, and its text also says "Make no edit". With a shell tool, only that text holds it back, because a shell can write a file.
4. Add this line to `AGENTS.md`: "After you edit a file in `.claude/agents/`, write the files of the other products again from it", with the folders that exist.

**Proof:** each file has the text and the tool limits of the source. Compare them one by one, because the formats differ. With `kiro-cli` installed, `kiro-cli agent validate --path <file>` exits 0 for each `.json` file in `.kiro/agents/`.

## Item 23: allow rules

This item is recommended. Write a rule only with consent.

1. Take the commands of items 1, 5, 6, 7 and 9, exactly as `AGENTS.md` names them, and no other command.
2. Read `references/allow-rules.md`, and write the rule for Claude Code and for the terminal program of Grok Build, when they are in use.
3. For each other product in use, put the text of that file into the report or the hand over. The maintainer adds the rule by hand.
4. Keep the rules that exist. Add no `deny` rule and no `ask` rule. Change no setting of the user.

**Proof:** the file names only those commands, besides the rules that existed before.

## Trust

A product applies some files of a repository only after a person trusted the folder. Say so in the report, for each product in use. `references/places.md` says what each product holds back.
