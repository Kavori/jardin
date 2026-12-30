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
2. Claude Code in use: copy the whole folder to `.claude/skills/<name>/`.
3. Kiro in use, with its IDE or with a CLI before 3.7.1: copy the whole folder to `.kiro/skills/<name>/`.
4. When a skill has its real folder in `.claude/skills/`, move it to `.agents/skills/` with `git mv`, and make the copy. Do this only with consent.
5. Do not link the folder `.claude` itself. Claude Code creates no worktree when `.claude` is a link.
6. Add this line to `AGENTS.md`, with the folders that exist: "After you edit a skill, replace its copy: `rm -r .claude/skills/<name>` and then `cp -R .agents/skills/<name> .claude/skills/<name>`."

Never put one of the 17 skills of Jardin into the repository. `interrogate` is not one of them: it is a file that Jardin writes for the repository.

**Proof:** `diff -r .agents/skills/<name> .claude/skills/<name>` prints nothing for each skill and each copy. The product that executes you lists the skill. When a new session is necessary to see it, start one or say that the maintainer must.

## Item 22: agent files

This item applies only when the repository has an agent file. Do not write a new agent.

1. The source is `.claude/agents/<name>.md`. When the only file is in the format of another product, make the source from it.
2. For each other product in use, read `references/agent-files.md` and write its file from the source.
3. An agent that must not edit has no edit tool in each format, and its text also says "Make no edit".
4. Add this line to `AGENTS.md`: "After you edit a file in `.claude/agents/`, write the files of the other products again from it", with the folders that exist.

**Proof:** each file has the text and the tool limits of the source. Compare them one by one, because the formats differ.

## Item 23: allow rules

This item is recommended. Write a rule only with consent.

1. Take the commands of items 1, 5, 6, 7 and 9, exactly as `AGENTS.md` names them, and no other command.
2. Read `references/allow-rules.md`, and write the rule for Claude Code and for the terminal program of Grok Build, when they are in use.
3. For each other product in use, put the text of that file into the report or the hand over. The maintainer adds the rule by hand.
4. Keep the rules that exist. Add no `deny` rule and no `ask` rule. Change no setting of the user.

**Proof:** the file names only those commands, besides the rules that existed before.

## Trust

A product applies some files of a repository only after a person trusted the folder. Say so in the report, for each product in use. `references/places.md` says what each product holds back.
