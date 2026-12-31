---
name: jardin-instructions
description: "Write or shorten AGENTS.md, the document of each layer, the list of areas and who to ask, and the map of the product. Use it when the instruction file is absent, long or false, or when only one agent product reads it."
---

# What an agent reads first

You own items 14, 17, 19 and 20 of the Jardin list. An agent reads `AGENTS.md` in every session, so each line of it costs something in every task. Write what changes what a reader does, and nothing else.

Paths in this file are relative to its folder. `references/example.md` holds a completed `AGENTS.md`, a layer document and a map. Read it before you write, and also `../jardin/references/writing.md`, the rules for the text.

When a person called you alone, read `../jardin/references/alone.md` first: report what you found and what you will write, and wait for a yes.

## Read what exists

1. Find every instruction file: `AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.cursor/rules/`, `.github/copilot-instructions.md`, `.kiro/steering/`, `.agents/rules/`, and the ones in subfolders.
2. Take each statement alone, and put it in one of these groups:

| The statement | What you propose |
|---|---|
| It repeats what the code, a type, a linter or the task runner already says | Remove it. Name the command of the tool |
| It is true, but nobody would act differently without it, such as "write clean code" | Remove it |
| It is false: a path that does not exist, a command that fails | Correct it from a proven command, or remove it |
| It is a rule on security, on data or on operations | Keep it with its words. When it holds for one layer only, move it to the document of that layer |
| It holds for one layer only | Move it to the document of that layer |
| It is a rule on a topic of `../jardin-conventions/SKILL.md` | Move it to the file of that topic |
| It explains how to run, test or operate the product in detail | Move it to the run skill |
| It changes what a reader does, and nothing enforces it | It stays |

   A statement can fit two rows. Then the first of these decides: false, a rule on security, data or operations, one layer, a topic, the run skill, no effect.
3. Never remove a rule on security, on data or on operations because it looks old. Ask.
4. The report names each text that moves and each one that goes away. Keep the words of a text that you move.

## Item 14: `AGENTS.md`

It has fewer than 200 lines, and these parts, in this order:

| Part | Content |
|---|---|
| First lines | What the product is, in one or two sentences. Then: "In a new worktree, run `<setup>` first", as `../jardin-environment/SKILL.md` says |
| Commands | The setup, the start, the health check, lint, types, the suite and one single test. Lint, types and test also in the form for one file. For the detail, the name of the run skill |
| Layers | One line for each: the folder, what it holds, what it must not import, and its document |
| Do not modify | Generated files, released migrations, copied code, files of another team. For each one, what to do instead |
| Areas and who to ask | Item 19 |
| Method | With Crisol installed: every change goes through Crisol, from the smallest to the biggest, and an agent can start a run itself for work that it is given. Take the text from item 26 of `../jardin-skills/SKILL.md`. With another method: the path of its document |
| Rules | One line for each file in `docs/standards/`, with the moment at which an agent reads it |
| Design | The five lines of `../jardin-design/SKILL.md`, with a user interface |
| Costly parts | The text of `../jardin-skills/SKILL.md`, when `interrogate` is installed |
| Skills | The run skill, each skill of `../jardin-skills/SKILL.md` with its task and its moment, and the lines on copies from `../jardin-products/SKILL.md` |

A part whose file does not exist gets no line. When a person called you alone, the run skill and the files of the topics can be absent. The text then stays in `AGENTS.md`, and your answer names the skill that owns it.

1. Take each command from a proof in a fresh worktree, and not from a document.
2. With no test that can fail, write no test command. Write "No tests yet", or "The tests cannot fail yet: do not rely on them".
3. The rule "A change updates the documents that it makes false" goes in only when the maintainer accepted it. It then names the documents.
4. No text for one agent product only. Several products read this file.
5. No duration, no version of a tool and no count that goes stale, unless a reader needs it for a decision.
6. With Claude Code in use, `CLAUDE.md` at the root is the one line `@AGENTS.md`. It holds nothing else, because Grok Build reads it too. It is a real file, and not a link. Keep it also when Claude Code can read `AGENTS.md` by itself: that read stops when a person adds a `CLAUDE.local.md`. `../jardin-products/references/places.md` has the reasons and the source.
7. No other instruction file holds content. Remove one, or replace it with a pointer, only with consent.
8. With Crisol installed, the part "Method" names no smallest size for a run, and it does not tell an agent to wait for a request that names Crisol. The approval of the specification page is a separate gate of Crisol. Never write that an agent can approve it.

## Item 17: the layer documents

This item applies when the code has layers or parts with rules of their own. A folder with no rule of its own gets no document.

1. Write `<layer>/AGENTS.md`, in fewer than 60 lines: what the layer holds, what it may import, the pattern to follow with the path of one good example, how to test it, and its traps.
2. With Claude Code in use, write `<layer>/CLAUDE.md` with the one line `@AGENTS.md`. With a `CLAUDE.md` at the root, Claude Code does not read `<layer>/AGENTS.md` by itself.
3. With Antigravity in use, write the rule file of `../jardin-products/references/places.md`.
4. Do not repeat a line of the root file. Point to the standard of a topic, and do not copy it.
5. Choose the example with care. An agent copies it.

## Item 19: the areas that require context beyond the code

Some work goes wrong although the code looks right, because a fact is outside the repository: a contract, a law, a customer, a production system.

1. Find candidates: deployment and infrastructure, payments, personal data, sign-in and permissions, e-mail to customers, contracts with partners, and files that one person alone changes in the history.
2. Propose each candidate at the report, with the reason. The maintainer says which ones are true, and who has the most context on each.
3. Under the heading "Areas and who to ask", write one line for each: the area, its folders, and the person. An agent, or the person who runs a change, can then ask them. Write the name as the maintainer gave it, and no private address.
4. The list blocks no change. Do not write that an agent leaves an area alone, or that it waits for the person. What nobody changes by hand goes under "Do not modify", and so does a rule of the team that forbids a change. Such a rule keeps its words.
5. When no area exists, write that sentence, after the maintainer confirmed it.

Never take the person from the history alone. The person with the most commits can be a former colleague.

## Item 20: the map of the product

This item is recommended. Write it with consent, in `docs/map.md`, and name it in `AGENTS.md`.

1. **Features:** a table with the feature, its route or screen, its folder and its test file. Take the features from the routes and the screens.
2. **Glossary:** 10 to 30 terms that the code and the team use with a meaning of their own. Define each one in one sentence, and name its type or table. Mark a term with two meanings.
3. **Paths:** three to six kinds of change, for example "add a route" or "add a column". For each one, the files in their order, and one commit or folder that did it well.

A product with one screen or one command needs no map. Say so at the report.

## Proof

1. `wc -l AGENTS.md` gives fewer than 200, and fewer than 60 for each layer document.
2. Each part of the table above is there, or its item does not apply.
3. Check each path in each file with a command. A path that does not exist is an error, also in the map.
4. Run each command as written, in a fresh worktree. Do not run one with an effect on a shared system, such as a deployment. Check that its target exists.
5. Each layer that `AGENTS.md` names has its document, and with Claude Code in use its `CLAUDE.md`.
6. The maintainer confirmed the list of the areas.
7. Read the file one time as a person who never saw the product. For each line, ask what they would do wrong without it. Remove a line with no answer.

Point 1 of the groups, and point 7 of the proof, are adapted from the skill `no-prose` of pstack 0.15.51, MIT licence. Its text is in `references/LICENSE-pstack`.
